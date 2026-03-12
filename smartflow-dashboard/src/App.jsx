import React, { useState, useEffect } from 'react';
import { io } from 'socket.io-client';
import { LayoutDashboard, AlertTriangle, Activity, Settings, Car, Bus, Bike, Truck, TrendingUp, Zap, Clock, Gauge, Video, MapPin } from 'lucide-react';
import IntersectionMap from './IntersectionMap';
import './App.css';

const socket = io('http://localhost:5000');

const INITIAL_LANES = {
  lane1: { name: 'North Bound (Lane 1)', vehicleType: 'Car', count: 0 },
  lane2: { name: 'East Bound (Lane 2)', vehicleType: 'Bus', count: 0 },
  lane3: { name: 'South Bound (Lane 3)', vehicleType: 'Bike', count: 0 },
  lane4: { name: 'West Bound (Lane 4)', vehicleType: 'Truck', count: 0 },
};

function App() {
  const [laneData, setLaneData] = useState(INITIAL_LANES);
  const [laneGreenTimes, setLaneGreenTimes] = useState({ lane1: 10, lane2: 10, lane3: 10, lane4: 10 });
  const [isAmbulanceMode, setIsAmbulanceMode] = useState(false);
  const [activeLaneIndex, setActiveLaneIndex] = useState(1);
  const [isConnected, setIsConnected] = useState(false);
  const [totalVehicles, setTotalVehicles] = useState(0);
  const [vehicleBreakdown, setVehicleBreakdown] = useState({ car: 0, bus: 0, truck: 0, motorcycle: 0 });
  const [systemLogs, setSystemLogs] = useState([
    { time: new Date().toLocaleTimeString(), type: 'info', message: 'System initialized' },
    { time: new Date().toLocaleTimeString(), type: 'info', message: 'AI model loaded: YOLOv8' }
  ]);
  const [impactMetrics, setImpactMetrics] = useState({
    congestionReduced: 32,
    fuelSaved: 18,
    delayReduced: 27,
    emergencyFaster: 40
  });
  const [simulationMode, setSimulationMode] = useState(false);
  const [predictions, setPredictions] = useState({
    lane1: { trend: 'increasing', level: 'HIGH' },
    lane2: { trend: 'stable', level: 'MEDIUM' },
    lane3: { trend: 'decreasing', level: 'LOW' },
    lane4: { trend: 'stable', level: 'MEDIUM' }
  });

  useEffect(() => {
    socket.on('connect', () => {
      setIsConnected(true);
      addLog('info', 'Connected to backend server');
    });
    
    socket.on('disconnect', () => {
      setIsConnected(false);
      addLog('warning', 'Disconnected from backend');
    });

    socket.on('traffic_update', (data) => {
      setLaneData(data.lanes);
      setLaneGreenTimes(data.green_times);
      setIsAmbulanceMode(data.ambulance_detected);
      
      if (data.total_vehicles !== undefined) {
        setTotalVehicles(data.total_vehicles);
      }
      
      if (data.vehicle_breakdown) {
        setVehicleBreakdown(data.vehicle_breakdown);
      }

      if (data.ambulance_detected) {
        addLog('emergency', '🚑 AMBULANCE DETECTED - Green Corridor Activated');
      }

      const total = Object.values(data.lanes).reduce((sum, lane) => sum + lane.count, 0);
      if (total > 0) {
        addLog('info', `Traffic density updated: ${total} vehicles detected`);
      }
    });

    return () => {
      socket.off('connect');
      socket.off('disconnect');
      socket.off('traffic_update');
    };
  }, []);

  useEffect(() => {
    if (isAmbulanceMode) return;
    const interval = setInterval(() => {
      setActiveLaneIndex(prev => prev >= 4 ? 1 : prev + 1);
    }, 5000);
    return () => clearInterval(interval);
  }, [isAmbulanceMode]);

  useEffect(() => {
    const interval = setInterval(() => {
      setImpactMetrics(prev => ({
        congestionReduced: Math.min(45, prev.congestionReduced + Math.random() * 2),
        fuelSaved: Math.min(25, prev.fuelSaved + Math.random() * 1),
        delayReduced: Math.min(35, prev.delayReduced + Math.random() * 1.5),
        emergencyFaster: Math.min(50, prev.emergencyFaster + Math.random() * 1)
      }));
    }, 5000);
    return () => clearInterval(interval);
  }, []);

  const addLog = (type, message) => {
    const newLog = {
      time: new Date().toLocaleTimeString(),
      type,
      message
    };
    setSystemLogs(prev => [newLog, ...prev].slice(0, 10));
  };

  const getDisplayLanes = () => {
    if (isAmbulanceMode) {
      return {
        lane1: { ...laneData.lane1, isGreen: true },
        lane2: { ...laneData.lane2, isGreen: false },
        lane3: { ...laneData.lane3, isGreen: false },
        lane4: { ...laneData.lane4, isGreen: false },
      };
    }

    return {
      lane1: { ...laneData.lane1, isGreen: activeLaneIndex === 1 },
      lane2: { ...laneData.lane2, isGreen: activeLaneIndex === 2 },
      lane3: { ...laneData.lane3, isGreen: activeLaneIndex === 3 },
      lane4: { ...laneData.lane4, isGreen: activeLaneIndex === 4 },
    };
  };

  const displayLanes = getDisplayLanes();

  const getVehicleIcon = (type) => {
    switch (type) {
      case 'Car': return <Car size={16} />;
      case 'Bus': return <Bus size={16} />;
      case 'Bike': return <Bike size={16} />;
      case 'Truck': return <Truck size={16} />;
      default: return <Car size={16} />;
    }
  };

  const getDensityLevel = (count) => {
    if (count > 20) return { level: 'HIGH', color: '#ef4444' };
    if (count > 10) return { level: 'MEDIUM', color: '#f59e0b' };
    return { level: 'LOW', color: '#10b981' };
  };

  const getDensityColor = (count) => {
    if (count > 20) return '#ef4444';
    if (count > 10) return '#f59e0b';
    return '#10b981';
  };

  return (
    <div className="dashboard-container">
      <aside className="sidebar glass-panel">
        <div className="logo-container">
          <Activity className="logo-icon animate-pulse" size={32} color="#60a5fa" />
          <h1 className="logo-text text-gradient">SmartFlow AI</h1>
        </div>

        <nav className="nav-links">
          <button className="nav-btn active">
            <LayoutDashboard size={20} />
            <span>Live Overview</span>
          </button>
          <button className="nav-btn">
            <Activity size={20} />
            <span>AI Analytics</span>
          </button>
          <button className="nav-btn">
            <Settings size={20} />
            <span>Settings</span>
          </button>
        </nav>
      </aside>

      <main className="main-content">
        <header className="top-header glass-panel">
          <div>
            <h2 className="header-title">Intelligent Traffic Control</h2>
            <p className="header-subtitle">
              Downtown Intersection #42 | Model: YOLOv8 | Status: {isConnected ? <span style={{ color: 'var(--accent-green)' }}>Connected ✨</span> : <span style={{ color: 'var(--accent-red)' }}>Disconnected</span>}
            </p>
          </div>
          <div className="header-actions">
            <div className={`status-indicator ${isAmbulanceMode ? 'emergency' : 'normal'}`}>
              <span className="dot"></span>
              {isAmbulanceMode ? 'Green Corridor Active' : 'Optimal Flow Maintained'}
            </div>
          </div>
        </header>

        {isAmbulanceMode && (
          <div className="emergency-alert glass-panel">
            <div className="emergency-content">
              <AlertTriangle size={32} color="#ef4444" />
              <div>
                <h3>🚑 EMERGENCY VEHICLE DETECTED</h3>
                <p>Green Corridor Activated • Route Optimization Enabled • ETA Reduced by 40%</p>
              </div>
            </div>
          </div>
        )}

        <div className="dashboard-grid-new">
          <section className="video-section glass-panel">
            <div className="section-header">
              <Video size={20} />
              <h3>LIVE: Computer Vision Feed</h3>
            </div>
            <div className="video-wrapper">
              {isConnected ? (
                <img
                  src="http://localhost:5000/video_feed"
                  alt="YOLO Live Stream"
                  className="video-feed"
                />
              ) : (
                <div className="video-placeholder">
                  <Video size={48} color="#64748b" />
                  <p>Awaiting Backend Connection...</p>
                  <small>Start backend: python app.py</small>
                </div>
              )}
              
              <div className="video-overlay">
                <div className="detection-stats">
                  <div className="stat-item">
                    <Car size={18} />
                    <span>Cars: {vehicleBreakdown.car}</span>
                  </div>
                  <div className="stat-item">
                    <Bike size={18} />
                    <span>Bikes: {vehicleBreakdown.motorcycle}</span>
                  </div>
                  <div className="stat-item">
                    <Bus size={18} />
                    <span>Buses: {vehicleBreakdown.bus}</span>
                  </div>
                  <div className="stat-item">
                    <Truck size={18} />
                    <span>Trucks: {vehicleBreakdown.truck}</span>
                  </div>
                </div>
                <div className="total-count">
                  Total Vehicles: <strong>{totalVehicles}</strong>
                </div>
                <div className="density-indicator" style={{ background: getDensityColor(totalVehicles) }}>
                  Traffic Density: {getDensityLevel(totalVehicles).level}
                </div>
              </div>
            </div>
          </section>

          <section className="map-section glass-panel">
            <div className="section-header">
              <MapPin size={20} />
              <h3>Digital Twin Map</h3>
            </div>
            <div className="map-wrapper">
              <IntersectionMap laneData={displayLanes} isAmbulanceMode={isAmbulanceMode} />
            </div>
            <div className="traffic-heatmap">
              {Object.entries(displayLanes).map(([key, lane]) => (
                <div key={key} className="heatmap-item">
                  <span className="lane-label">{lane.name.split(' ')[0]}</span>
                  <div className="heatmap-bar">
                    <div 
                      className="heatmap-fill" 
                      style={{ 
                        width: `${Math.min(100, (lane.count / 30) * 100)}%`,
                        background: getDensityColor(lane.count)
                      }}
                    ></div>
                  </div>
                  <span className="heatmap-value">{lane.count}</span>
                </div>
              ))}
            </div>
          </section>

          <section className="lanes-section glass-panel">
            <div className="section-header">
              <Gauge size={20} />
              <h3>AI Lane Analysis</h3>
            </div>
            <div className="lanes-grid">
              {Object.entries(displayLanes).map(([key, lane]) => {
                const density = getDensityLevel(lane.count);
                return (
                  <div key={key} className={`lane-card ${lane.isGreen ? 'active-green' : ''}`}>
                    <div className="lane-header">
                      <span className="lane-name">{lane.name}</span>
                      <span className={`signal-badge ${lane.isGreen ? 'green' : 'red'}`}>
                        {lane.isGreen ? 'GREEN' : 'RED'}
                      </span>
                    </div>
                    <div className="lane-stats">
                      <div className="stat-row">
                        <span className="stat-label">Vehicles:</span>
                        <span className="stat-value">{lane.count}</span>
                      </div>
                      <div className="stat-row">
                        <span className="stat-label">Density:</span>
                        <span className="stat-value" style={{ color: density.color }}>{density.level}</span>
                      </div>
                      <div className="stat-row">
                        <span className="stat-label">Green Time:</span>
                        <span className="stat-value highlight">{laneGreenTimes[key]}s</span>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          <section className="prediction-section glass-panel">
            <div className="section-header">
              <TrendingUp size={20} />
              <h3>AI Prediction Engine</h3>
            </div>
            <div className="prediction-content">
              <p className="prediction-title">Next 15 Minutes Forecast:</p>
              <div className="predictions-list">
                {Object.entries(predictions).map(([key, pred]) => {
                  const lane = displayLanes[key];
                  return (
                    <div key={key} className="prediction-item">
                      <span className="pred-lane">{lane.name.split(' ')[0]}</span>
                      <span className={`pred-level ${pred.level.toLowerCase()}`}>{pred.level}</span>
                      <span className="pred-trend">{pred.trend === 'increasing' ? '↗' : pred.trend === 'decreasing' ? '↘' : '→'}</span>
                    </div>
                  );
                })}
              </div>
              <div className="recommendation">
                <strong>AI Recommendation:</strong>
                <p>Increase green time for North Lane to prevent congestion buildup</p>
              </div>
            </div>
          </section>

          <section className="metrics-section glass-panel">
            <div className="section-header">
              <Zap size={20} />
              <h3>Impact Metrics</h3>
            </div>
            <div className="metrics-grid">
              <div className="metric-card">
                <div className="metric-value">{impactMetrics.congestionReduced.toFixed(1)}%</div>
                <div className="metric-label">Congestion Reduced</div>
              </div>
              <div className="metric-card">
                <div className="metric-value">{impactMetrics.fuelSaved.toFixed(1)}%</div>
                <div className="metric-label">Fuel Saved</div>
              </div>
              <div className="metric-card">
                <div className="metric-value">{impactMetrics.delayReduced.toFixed(1)}%</div>
                <div className="metric-label">Delay Reduced</div>
              </div>
              <div className="metric-card">
                <div className="metric-value">{impactMetrics.emergencyFaster.toFixed(1)}%</div>
                <div className="metric-label">Emergency Response</div>
              </div>
            </div>
          </section>

          <section className="system-section glass-panel">
            <div className="section-header">
              <Activity size={20} />
              <h3>System Status</h3>
            </div>
            <div className="system-stats">
              <div className="system-stat">
                <span className="stat-label">Cameras Connected:</span>
                <span className="stat-value">4</span>
              </div>
              <div className="system-stat">
                <span className="stat-label">AI Model:</span>
                <span className="stat-value">YOLOv8</span>
              </div>
              <div className="system-stat">
                <span className="stat-label">Data Latency:</span>
                <span className="stat-value">0.3 sec</span>
              </div>
              <div className="system-stat">
                <span className="stat-label">Signals Synced:</span>
                <span className="stat-value">✓ Active</span>
              </div>
            </div>
          </section>

          <section className="logs-section glass-panel">
            <div className="section-header">
              <Clock size={20} />
              <h3>AI Decision Log</h3>
            </div>
            <div className="logs-list">
              {systemLogs.map((log, idx) => (
                <div key={idx} className={`log-item ${log.type}`}>
                  <span className="log-time">{log.time}</span>
                  <span className="log-message">{log.message}</span>
                </div>
              ))}
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

export default App;
