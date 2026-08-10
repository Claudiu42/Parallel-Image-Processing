import { useState, useEffect } from 'react'
import './index.css'

const ALGORITHMS = [
  { id: 'grayscale', label: 'Grayscale (Luminosity)' },
  { id: 'gaussian_blur', label: 'Gaussian Blur' },
  { id: 'sobel_edge', label: 'Sobel Edge Detection' },
  { id: 'invert', label: 'Invert Colors' },
  { id: 'brightness', label: 'Increase Brightness' }
]

function App() {
  const [files, setFiles] = useState([])
  const [tasks, setTasks] = useState({}) // state pentru track-uirea task-urilor
  const [loading, setLoading] = useState(false)
  
  const [batchStartTime, setBatchStartTime] = useState(null)
  const [batchEndTime, setBatchEndTime] = useState(null)
  
  const [selectedAlgos, setSelectedAlgos] = useState(['grayscale'])
  const [algoParams, setAlgoParams] = useState({
    gaussian_blur: { iterations: 10 },
    brightness: { value: 0 }
  })
  const [executionMode, setExecutionMode] = useState('compare')

  const handleFileChange = (e) => {
    if (e.target.files) {
      setFiles(Array.from(e.target.files))
      setTasks({})
    }
  }

  const toggleAlgo = (algoId) => {
    setSelectedAlgos(prev => {
      if (prev.includes(algoId)) {
        return prev.filter(id => id !== algoId)
      } else {
        return [...prev, algoId]
      }
    })
  }

  const handleParamChange = (algoId, paramName, value) => {
    setAlgoParams(prev => ({
      ...prev,
      [algoId]: {
        ...prev[algoId],
        [paramName]: Number(value)
      }
    }))
  }

  const handleUpload = async () => {
    if (files.length === 0 || selectedAlgos.length === 0) return
    
    setLoading(true)
    setTasks({})
    setBatchStartTime(Date.now())
    setBatchEndTime(null)
    
    const operationsPayload = selectedAlgos.map(algoId => {
      if (algoId === 'gaussian_blur' || algoId === 'brightness') {
        return { name: algoId, params: algoParams[algoId] }
      }
      return { name: algoId }
    })
    
    const formData = new FormData()
    files.forEach(file => {
      formData.append('files', file)
    })
    formData.append('operations', JSON.stringify(operationsPayload))
    formData.append('mode', executionMode)

    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiUrl}/upload`, {
        method: 'POST',
        body: formData,
      })
      
      const data = await response.json()
      if (data.tasks) {
        const initialTasks = {}
        data.tasks.forEach(t => {
          initialTasks[t.task_id] = { 
            status: 'PENDING', 
            filename: t.filename 
          }
        })
        setTasks(initialTasks)
      }
    } catch (error) {
      console.error('A picat conexiunea cu serverul Python la upload:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    const pendingTaskIds = Object.keys(tasks).filter(id => tasks[id].status === 'PENDING')
    if (pendingTaskIds.length === 0) return;
    
    const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
    
    const intervalId = setInterval(async () => {
      const updates = {}
      
      for (const taskId of pendingTaskIds) {
        try {
          const response = await fetch(`${apiUrl}/status/${taskId}`)
          const data = await response.json()
          
          if (data.status !== 'PENDING') {
            updates[taskId] = { status: data.status }
            
            if (data.status === 'SUCCESS' && data.result) {
              if (data.result.metrics) {
                updates[taskId].metrics = data.result.metrics
              }
              if (data.result.original && data.result.processed) {
                const originalPath = data.result.original.split('/uploads/')[1]
                const processedPath = data.result.processed.split('/uploads/')[1]
                const timestamp = new Date().getTime()
                updates[taskId].images = {
                  original: `${apiUrl}/uploads/${originalPath}?t=${timestamp}`,
                  processed: `${apiUrl}/uploads/${processedPath}?t=${timestamp}`
                }
              }
            } else if (data.status === 'FAILURE') {
               updates[taskId].error = data.error
            }
          }
        } catch (error) {
          console.error(`Eroare la functia de polling (status check) pentru ID-ul ${taskId}:`, error)
        }
      }
      
      if (Object.keys(updates).length > 0) {
        setTasks(prev => {
          const next = { ...prev }
          for (const [id, update] of Object.entries(updates)) {
            next[id] = { ...next[id], ...update }
          }
          return next
        })
      }
    }, 2000)

    return () => clearInterval(intervalId)
  }, [tasks])

  useEffect(() => {
    if (Object.keys(tasks).length > 0) {
      const allDone = !Object.values(tasks).some(t => t.status === 'PENDING')
      if (allDone && batchStartTime && !batchEndTime) {
        setBatchEndTime(Date.now())
      }
    }
  }, [tasks, batchStartTime, batchEndTime])

  const hasPending = Object.values(tasks).some(t => t.status === 'PENDING')
  
  const taskValues = Object.values(tasks)
  const isFinished = taskValues.length > 0 && !hasPending
  
  let totalSeq = 0
  let totalPar = 0
  let successCount = 0
  
  if (isFinished) {
    taskValues.forEach(t => {
      if (t.status === 'SUCCESS' && t.metrics) {
        if (t.metrics.sequential_time) totalSeq += t.metrics.sequential_time
        if (t.metrics.parallel_time) totalPar += t.metrics.parallel_time
        successCount++
      }
    })
  }
  
  const globalSpeedup = totalPar > 0 ? (totalSeq / totalPar).toFixed(2) : 0
  const wallClockTime = batchEndTime && batchStartTime ? ((batchEndTime - batchStartTime) / 1000).toFixed(2) : 0

  return (
    <div className="app-container">
      <h1>Procesare Paralelă de Imagini</h1>
      <p style={{ color: '#94a3b8', marginBottom: '2rem' }}>
        Alege mai multe imagini simultan pentru a testa paralelizarea procesării.
      </p>

      <div className="card">
        <div className="file-input-wrapper">
          <input 
            type="file" 
            multiple
            accept="image/*" 
            onChange={handleFileChange} 
          />
          {files.length > 0 && (
            <p style={{ color: '#38bdf8', marginTop: '10px' }}>
              Ai selectat {files.length} {files.length === 1 ? 'imagine' : 'imagini'}
            </p>
          )}
        </div>
        
        <div className="options-container" style={{ textAlign: 'left', margin: '20px 0', padding: '15px', background: 'rgba(0,0,0,0.2)', borderRadius: '12px' }}>
          <h3 style={{ marginTop: 0, fontSize: '1.1em', color: '#38bdf8' }}>1. Secvență Algoritmi</h3>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px' }}>
            {ALGORITHMS.map(algo => (
              <div key={algo.id} style={{ display: 'flex', flexDirection: 'column', background: 'rgba(255,255,255,0.05)', padding: '10px', borderRadius: '8px' }}>
                <label style={{ display: 'flex', alignItems: 'center', cursor: 'pointer' }}>
                  <input 
                    type="checkbox" 
                    checked={selectedAlgos.includes(algo.id)}
                    onChange={() => toggleAlgo(algo.id)}
                    style={{ marginRight: '8px', width: '18px', height: '18px' }}
                  />
                  {algo.label}
                </label>
                
                {selectedAlgos.includes('gaussian_blur') && algo.id === 'gaussian_blur' && (
                  <div style={{ marginTop: '10px', paddingLeft: '26px' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85em', color: '#94a3b8' }}>
                      <span>Intensitate Blur:</span>
                      <span>{algoParams.gaussian_blur.iterations}</span>
                    </div>
                    <input 
                      type="range" 
                      min="1" max="50" 
                      value={algoParams.gaussian_blur.iterations}
                      onChange={(e) => handleParamChange('gaussian_blur', 'iterations', e.target.value)}
                      style={{ width: '100%', cursor: 'pointer' }}
                    />
                  </div>
                )}
                
                {selectedAlgos.includes('brightness') && algo.id === 'brightness' && (
                  <div style={{ marginTop: '10px', paddingLeft: '26px' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85em', color: '#94a3b8' }}>
                      <span>Valoare Luminozitate:</span>
                      <span>{algoParams.brightness.value > 0 ? `+${algoParams.brightness.value}` : algoParams.brightness.value}</span>
                    </div>
                    <input 
                      type="range" 
                      min="-100" max="100" 
                      value={algoParams.brightness.value}
                      onChange={(e) => handleParamChange('brightness', 'value', e.target.value)}
                      style={{ width: '100%', cursor: 'pointer' }}
                    />
                  </div>
                )}
              </div>
            ))}
          </div>

          <h3 style={{ margin: '20px 0 10px 0', fontSize: '1.1em', color: '#38bdf8' }}>2. Mod Execuție</h3>
          <select 
            value={executionMode} 
            onChange={(e) => setExecutionMode(e.target.value)}
            style={{ width: '100%', padding: '10px', borderRadius: '8px', background: '#1e293b', color: 'white', border: '1px solid #334155' }}
          >
            <option value="sequential">Secvențial (Standard)</option>
            <option value="parallel">Paralel (Multiprocessing)</option>
            <option value="compare">Compară Performanța (Ambele)</option>
          </select>
        </div>
        
        <button 
          onClick={handleUpload} 
          disabled={files.length === 0 || loading || hasPending || selectedAlgos.length === 0}
        >
          {loading ? 'Se trimit fișierele...' : `Procesează ${files.length} ${files.length === 1 ? 'Imagine' : 'Imagini'}`}
        </button>

      </div>

      {Object.keys(tasks).length > 0 && (
        <div style={{ marginTop: '2rem' }}>
          <h2 style={{ color: 'white', marginBottom: '1.5rem' }}>Rezultate Procesare</h2>
          
          {isFinished && successCount > 0 && (
            <div className="card" style={{ marginBottom: '2rem', background: 'linear-gradient(145deg, rgba(15, 23, 42, 0.9), rgba(30, 41, 59, 0.9))', border: '1px solid #38bdf8', boxShadow: '0 4px 20px rgba(56, 189, 248, 0.15)' }}>
              <h3 style={{ color: '#38bdf8', marginTop: 0, marginBottom: '1.5rem', textAlign: 'center', fontSize: '1.4em' }}>🚀 Statistici Batch (Global)</h3>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: '15px', textAlign: 'center' }}>
                <div style={{ background: 'rgba(255,255,255,0.05)', padding: '15px', borderRadius: '8px' }}>
                  <div style={{ color: '#94a3b8', fontSize: '0.9em', marginBottom: '8px' }}>Imagini Procesate</div>
                  <div style={{ fontSize: '1.5em', fontWeight: 'bold', color: 'white' }}>{successCount} / {taskValues.length}</div>
                </div>
                <div style={{ background: 'rgba(255,255,255,0.05)', padding: '15px', borderRadius: '8px' }}>
                  <div style={{ color: '#94a3b8', fontSize: '0.9em', marginBottom: '8px' }}>Timp Real (Așteptare)</div>
                  <div style={{ fontSize: '1.5em', fontWeight: 'bold', color: 'white' }}>{wallClockTime}s</div>
                </div>
                {totalSeq > 0 && (
                  <div style={{ background: 'rgba(255,255,255,0.05)', padding: '15px', borderRadius: '8px' }}>
                    <div style={{ color: '#94a3b8', fontSize: '0.9em', marginBottom: '8px' }}>Total Secvențial</div>
                    <div style={{ fontSize: '1.5em', fontWeight: 'bold', color: '#f87171' }}>{totalSeq.toFixed(2)}s</div>
                  </div>
                )}
                {totalPar > 0 && (
                  <div style={{ background: 'rgba(255,255,255,0.05)', padding: '15px', borderRadius: '8px' }}>
                    <div style={{ color: '#94a3b8', fontSize: '0.9em', marginBottom: '8px' }}>Total Paralel</div>
                    <div style={{ fontSize: '1.5em', fontWeight: 'bold', color: '#4ade80' }}>{totalPar.toFixed(2)}s</div>
                  </div>
                )}
                {globalSpeedup > 0 && (
                  <div style={{ background: 'rgba(56, 189, 248, 0.1)', padding: '15px', borderRadius: '8px', border: '1px solid rgba(56, 189, 248, 0.3)' }}>
                    <div style={{ color: '#38bdf8', fontSize: '0.9em', marginBottom: '8px', fontWeight: 'bold' }}>Speedup Global</div>
                    <div style={{ fontSize: '1.6em', fontWeight: 'bold', color: '#fcd34d' }}>{globalSpeedup}x</div>
                  </div>
                )}
              </div>
            </div>
          )}
          
          <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
            {Object.entries(tasks).map(([id, task]) => (
              <div key={id} className="card" style={{ padding: '20px', textAlign: 'left' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
                  <h3 style={{ margin: 0, color: '#f8fafc' }}>{task.filename}</h3>
                  <div className={`status-badge status-${task.status}`} style={{ margin: 0 }}>
                    {task.status === 'PENDING' ? '⏳ PENDING' : 
                     task.status === 'SUCCESS' ? '✅ SUCCESS' : 
                     task.status === 'FAILURE' ? '❌ FAILURE' : task.status}
                  </div>
                </div>

                {task.status === 'SUCCESS' && task.metrics && (
                  <div style={{ marginBottom: '20px', padding: '15px', background: 'rgba(16, 185, 129, 0.1)', borderRadius: '12px', border: '1px solid rgba(16, 185, 129, 0.2)' }}>
                    <h4 style={{ margin: '0 0 10px 0', color: '#10b981' }}>Metrici Performanță:</h4>
                    <ul style={{ margin: 0, paddingLeft: '20px', lineHeight: '1.8' }}>
                      {task.metrics.sequential_time && <li>Timp Secvențial: <strong>{task.metrics.sequential_time} sec</strong></li>}
                      {task.metrics.parallel_time && <li>Timp Paralel: <strong>{task.metrics.parallel_time} sec</strong></li>}
                      {task.metrics.speedup && <li>Accelerație (Speedup): <strong style={{color: '#fcd34d'}}>{task.metrics.speedup}x</strong></li>}
                      {task.metrics.efficiency && <li>Eficiență: <strong>{task.metrics.efficiency}</strong></li>}
                    </ul>
                  </div>
                )}
                
                {task.status === 'SUCCESS' && task.images && (
                  <div style={{ display: 'flex', gap: '20px', flexWrap: 'wrap' }}>
                    <div style={{ flex: '1', minWidth: '200px' }}>
                      <p style={{ color: '#94a3b8', margin: '0 0 5px 0', fontSize: '0.9em' }}>Originală</p>
                      <img src={task.images.original} alt="Original" style={{ width: '100%', borderRadius: '8px', border: '2px solid #334155' }} />
                    </div>
                    <div style={{ flex: '1', minWidth: '200px' }}>
                      <p style={{ color: '#38bdf8', margin: '0 0 5px 0', fontSize: '0.9em' }}>Procesată</p>
                      <img src={task.images.processed} alt="Processed" style={{ width: '100%', borderRadius: '8px', border: '2px solid #38bdf8' }} />
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default App
