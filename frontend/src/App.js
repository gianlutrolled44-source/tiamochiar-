import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8001/api';

function App() {
  const [activeTab, setActiveTab] = useState('bot');
  const [botStatus, setBotStatus] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState(null);

  // Bot Manager State
  const [botConfig, setBotConfig] = useState({
    token: '',
    channel_name: 'testata',
    channel_count: 50,
    reminder_message: '⚠️ TESTATA REMINDER ⚠️'
  });

  // Hazard Operations State
  const [hazardToken, setHazardToken] = useState('');
  const [hazardParams, setHazardParams] = useState({});
  const [activeOperations, setActiveOperations] = useState([]);

  // Grabber State
  const [grabberWebhook, setGrabberWebhook] = useState('');
  const [grabberConfig, setGrabberConfig] = useState({
    tokenGrabber: { filename: 'token_grabber', outputType: 'py' },
    ipGrabber: { grabType: 'html' },
    infoGrabber: { filename: 'info_grabber', outputType: 'py' }
  });

  // Stats State
  const [dashboardStats, setDashboardStats] = useState(null);

  useEffect(() => {
    fetchBotStatus();
    fetchDashboardStats();
    const interval = setInterval(() => {
      fetchBotStatus();
      fetchActiveOperations();
    }, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchBotStatus = async () => {
    try {
      const response = await axios.get(`${API_URL}/bot/status`);
      setBotStatus(response.data);
    } catch (error) {
      console.error('Error fetching bot status:', error);
    }
  };

  const fetchDashboardStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/dashboard/stats`);
      setDashboardStats(response.data);
    } catch (error) {
      console.error('Error fetching dashboard stats:', error);
    }
  };

  const fetchActiveOperations = async () => {
    try {
      const response = await axios.get(`${API_URL}/hazard/operations/active`);
      if (response.data.success) {
        setActiveOperations(Object.entries(response.data.operations));
      }
    } catch (error) {
      console.error('Error fetching active operations:', error);
    }
  };

  const showMessage = (text, type = 'success') => {
    setMessage({ text, type });
    setTimeout(() => setMessage(null), 5000);
  };

  const startBot = async () => {
    if (!botConfig.token) {
      showMessage('Token Discord richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/bot/start`, botConfig);
      showMessage('Bot avviato con successo!', 'success');
      fetchBotStatus();
    } catch (error) {
      showMessage(error.response?.data?.detail || 'Errore avvio bot', 'error');
    } finally {
      setLoading(false);
    }
  };

  const stopBot = async () => {
    setLoading(true);
    try {
      await axios.post(`${API_URL}/bot/stop`);
      showMessage('Bot fermato con successo!', 'success');
      fetchBotStatus();
    } catch (error) {
      showMessage(error.response?.data?.detail || 'Errore stop bot', 'error');
    } finally {
      setLoading(false);
    }
  };

  const executeHazardOperation = async (endpoint, params) => {
    if (!hazardToken) {
      showMessage('Token utente richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const payload = { token: hazardToken, ...params };
      const response = await axios.post(`${API_URL}/hazard/${endpoint}`, payload);
      showMessage(response.data.message || 'Operazione avviata!', 'success');
      fetchActiveOperations();
    } catch (error) {
      showMessage(error.response?.data?.error || 'Errore operazione', 'error');
    } finally {
      setLoading(false);
    }
  };

  const stopOperation = async (operationId) => {
    try {
      await axios.post(`${API_URL}/hazard/operation/${operationId}/stop`);
      showMessage('Operazione fermata', 'success');
      fetchActiveOperations();
    } catch (error) {
      showMessage('Errore stop operazione', 'error');
    }
  };

  // Grabber Functions
  const createTokenGrabber = async () => {
    if (!grabberWebhook) {
      showMessage('Webhook richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/grabber/token-grabber`, {
        webhook: grabberWebhook,
        filename: grabberConfig.tokenGrabber.filename,
        output_type: grabberConfig.tokenGrabber.outputType
      });
      if (response.data.success) {
        showMessage(`Token Grabber creato: ${response.data.files?.length || 0} file(s)`, 'success');
      } else {
        showMessage(response.data.error || 'Errore creazione', 'error');
      }
    } catch (error) {
      showMessage(error.response?.data?.error || 'Errore', 'error');
    } finally {
      setLoading(false);
    }
  };

  const createIPGrabber = async () => {
    if (!grabberWebhook) {
      showMessage('Webhook richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/grabber/ip-grabber`, {
        webhook: grabberWebhook,
        grab_type: grabberConfig.ipGrabber.grabType
      });
      if (response.data.success) {
        showMessage('IP Grabber creato!', 'success');
      } else {
        showMessage(response.data.error || 'Errore creazione', 'error');
      }
    } catch (error) {
      showMessage(error.response?.data?.error || 'Errore', 'error');
    } finally {
      setLoading(false);
    }
  };

  const createInfoGrabber = async () => {
    if (!grabberWebhook) {
      showMessage('Webhook richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/grabber/info-grabber`, {
        webhook: grabberWebhook,
        filename: grabberConfig.infoGrabber.filename,
        output_type: grabberConfig.infoGrabber.outputType
      });
      if (response.data.success) {
        showMessage(`Info Grabber creato: ${response.data.files?.length || 0} file(s)`, 'success');
      } else {
        showMessage(response.data.error || 'Errore creazione', 'error');
      }
    } catch (error) {
      showMessage(error.response?.data?.error || 'Errore', 'error');
    } finally {
      setLoading(false);
    }
  };

  const createQRGrabber = async () => {
    if (!grabberWebhook) {
      showMessage('Webhook richiesto!', 'error');
      return;
    }
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/grabber/qr-grabber`, {
        webhook: grabberWebhook
      });
      if (response.data.success) {
        showMessage('QR Grabber creato!', 'success');
      } else {
        showMessage(response.data.error || 'Errore creazione', 'error');
      }
    } catch (error) {
      showMessage(error.response?.data?.error || 'Errore', 'error');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      {/* Header */}
      <div className="terminal-header">
        <div className="ascii-art">{`
    ██╗  ██╗ █████╗ ███████╗ █████╗ ██████╗ ██████╗ 
    ██║  ██║██╔══██╗╚══███╔╝██╔══██╗██╔══██╗██╔══██╗
    ███████║███████║  ███╔╝ ███████║██████╔╝██║  ██║
    ██╔══██║██╔══██║ ███╔╝  ██╔══██║██╔══██╗██║  ██║
    ██║  ██║██║  ██║███████╗██║  ██║██║  ██║██████╔╝
    ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ 
        `}</div>
        <h1>HAZARD DASHBOARD</h1>
        <div className="subtitle">🎮 Unified Control Center v2.0 🎮</div>
      </div>

      {/* Message Alert */}
      {message && (
        <div className={`alert alert-${message.type}`}>
          {message.text}
        </div>
      )}

      {/* Tabs */}
      <div className="tab-container">
        <button 
          className={`tab ${activeTab === 'bot' ? 'active' : ''}`}
          onClick={() => setActiveTab('bot')}
        >
          🤖 Bot Manager
        </button>
        <button 
          className={`tab ${activeTab === 'hazard' ? 'active' : ''}`}
          onClick={() => setActiveTab('hazard')}
        >
          ⚠️ Hazard Nuker
        </button>
        <button 
          className={`tab ${activeTab === 'grabbers' ? 'active' : ''}`}
          onClick={() => setActiveTab('grabbers')}
        >
          🎣 Grabbers
        </button>
        <button 
          className={`tab ${activeTab === 'operations' ? 'active' : ''}`}
          onClick={() => setActiveTab('operations')}
        >
          📊 Operations
        </button>
        <button 
          className={`tab ${activeTab === 'stats' ? 'active' : ''}`}
          onClick={() => setActiveTab('stats')}
        >
          📈 Statistics
        </button>
      </div>

      {/* Bot Manager Tab */}
      {activeTab === 'bot' && (
        <div className="dashboard-grid">
          <div className="dashboard-card">
            <div className="card-header">
              <h2>🤖 Discord Bot Status</h2>
              {botStatus && (
                <span className={`status-indicator ${botStatus.is_running ? 'running' : 'stopped'}`}></span>
              )}
            </div>
            {botStatus && (
              <div>
                <p><strong>Status:</strong> {botStatus.is_running ? '🟢 Running' : '🔴 Stopped'}</p>
                {botStatus.is_running && botStatus.config && (
                  <div style={{ marginTop: '10px', fontSize: '0.9rem' }}>
                    <p><strong>Channel:</strong> {botStatus.config.channel_name}</p>
                    <p><strong>Count:</strong> {botStatus.config.channel_count}</p>
                  </div>
                )}
              </div>
            )}
            <div style={{ marginTop: '20px' }}>
              {botStatus?.is_running ? (
                <button className="btn btn-danger" onClick={stopBot} disabled={loading}>
                  {loading ? 'Stopping...' : 'Stop Bot'}
                </button>
              ) : (
                <button className="btn" onClick={startBot} disabled={loading}>
                  {loading ? 'Starting...' : 'Start Bot'}
                </button>
              )}
            </div>
          </div>

          <div className="dashboard-card">
            <div className="card-header">
              <h2>⚙️ Bot Configuration</h2>
            </div>
            <div className="form-group">
              <label>Discord Bot Token</label>
              <input
                type="password"
                className="form-control"
                placeholder="Bot Token..."
                value={botConfig.token}
                onChange={(e) => setBotConfig({...botConfig, token: e.target.value})}
              />
            </div>
            <div className="form-group">
              <label>Channel Name</label>
              <input
                type="text"
                className="form-control"
                placeholder="testata"
                value={botConfig.channel_name}
                onChange={(e) => setBotConfig({...botConfig, channel_name: e.target.value})}
              />
            </div>
            <div className="form-group">
              <label>Channel Count</label>
              <input
                type="number"
                className="form-control"
                value={botConfig.channel_count}
                onChange={(e) => setBotConfig({...botConfig, channel_count: parseInt(e.target.value)})}
              />
            </div>
            <div className="form-group">
              <label>Reminder Message</label>
              <input
                type="text"
                className="form-control"
                value={botConfig.reminder_message}
                onChange={(e) => setBotConfig({...botConfig, reminder_message: e.target.value})}
              />
            </div>
          </div>
        </div>
      )}

      {/* Hazard Nuker Tab */}
      {activeTab === 'hazard' && (
        <div>
          <div className="dashboard-card" style={{ marginBottom: '20px' }}>
            <div className="card-header">
              <h2>🔑 User Token</h2>
            </div>
            <div className="form-group">
              <label>Discord User Token (NOT Bot Token)</label>
              <input
                type="password"
                className="form-control"
                placeholder="User Token..."
                value={hazardToken}
                onChange={(e) => setHazardToken(e.target.value)}
              />
            </div>
            <div className="alert alert-warning">
              ⚠️ WARNING: Use ONLY on accounts you own. These operations are DESTRUCTIVE and IRREVERSIBLE!
            </div>
          </div>

          <div className="dashboard-grid">
            <div className="dashboard-card">
              <div className="card-header">
                <h2>💥 Destructive Operations</h2>
              </div>
              <div className="menu-grid">
                <div className="menu-item" onClick={() => executeHazardOperation('unfriend-all', {})}>
                  <div className="icon">👥</div>
                  <div className="label">Unfriend All</div>
                </div>
                <div className="menu-item" onClick={() => executeHazardOperation('delete-leave-servers', {})}>
                  <div className="icon">🏠</div>
                  <div className="label">Leave Servers</div>
                </div>
                <div className="menu-item" onClick={() => executeHazardOperation('block-friends', {})}>
                  <div className="icon">🚫</div>
                  <div className="label">Block Friends</div>
                </div>
                <div className="menu-item" onClick={() => executeHazardOperation('delete-dms', {})}>
                  <div className="icon">💬</div>
                  <div className="label">Delete DMs</div>
                </div>
              </div>
            </div>

            <div className="dashboard-card">
              <div className="card-header">
                <h2>🛠️ Account Operations</h2>
              </div>
              <div className="menu-grid">
                <div className="menu-item" onClick={() => executeHazardOperation('account-info', {})}>
                  <div className="icon">ℹ️</div>
                  <div className="label">Account Info</div>
                </div>
                <div className="menu-item" onClick={() => executeHazardOperation('token-login', {})}>
                  <div className="icon">🔐</div>
                  <div className="label">Token Login</div>
                </div>
                <div className="menu-item" onClick={() => {
                  const duration = prompt('Seizure duration (seconds):', '60');
                  if (duration) executeHazardOperation('seizure-mode', { duration: parseInt(duration) });
                }}>
                  <div className="icon">⚡</div>
                  <div className="label">Seizure Mode</div>
                </div>
                <div className="menu-item" onClick={() => executeHazardOperation('token-disable', {})}>
                  <div className="icon">🔒</div>
                  <div className="label">Disable Token</div>
                </div>
              </div>
            </div>

            <div className="dashboard-card">
              <div className="card-header">
                <h2>📤 Mass Actions</h2>
              </div>
              <div className="menu-grid">
                <div className="menu-item" onClick={() => {
                  const message = prompt('Message to send:');
                  if (message) executeHazardOperation('mass-dm', { message });
                }}>
                  <div className="icon">📧</div>
                  <div className="label">Mass DM</div>
                </div>
                <div className="menu-item" onClick={() => {
                  const serverName = prompt('Server name:');
                  const count = prompt('How many servers?', '10');
                  if (serverName) executeHazardOperation('spam-create-servers', { 
                    server_name: serverName, 
                    count: parseInt(count) 
                  });
                }}>
                  <div className="icon">🏗️</div>
                  <div className="label">Spam Servers</div>
                </div>
              </div>
            </div>

            <div className="dashboard-card">
              <div className="card-header">
                <h2>🔧 Tools</h2>
              </div>
              <div className="menu-grid">
                <div className="menu-item" onClick={() => {
                  const webhook = prompt('Webhook URL:');
                  const message = prompt('Message:', 'Test');
                  const count = prompt('Count:', '100');
                  if (webhook) executeHazardOperation('webhook-destroyer', { 
                    webhook, 
                    message, 
                    count: parseInt(count) 
                  });
                }}>
                  <div className="icon">💣</div>
                  <div className="label">Webhook Spam</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Grabbers Tab */}
      {activeTab === 'grabbers' && (
        <div>
          <div className="dashboard-card" style={{ marginBottom: '20px' }}>
            <div className="card-header">
              <h2>🔗 Webhook Configuration</h2>
            </div>
            <div className="form-group">
              <label>Discord Webhook URL (Required for all grabbers)</label>
              <input
                type="text"
                className="form-control"
                placeholder="https://discord.com/api/webhooks/..."
                value={grabberWebhook}
                onChange={(e) => setGrabberWebhook(e.target.value)}
              />
            </div>
            <div className="alert alert-info">
              ℹ️ INFO: The webhook will receive all grabbed data. Files are saved in generated_grabbers/
            </div>
          </div>

          <div className="dashboard-grid">
            {/* Token Grabber */}
            <div className="dashboard-card">
              <div className="card-header">
                <h2>🎣 Token Grabber</h2>
              </div>
              <div className="form-group">
                <label>Filename</label>
                <input
                  type="text"
                  className="form-control"
                  placeholder="token_grabber"
                  value={grabberConfig.tokenGrabber.filename}
                  onChange={(e) => setGrabberConfig({
                    ...grabberConfig,
                    tokenGrabber: { ...grabberConfig.tokenGrabber, filename: e.target.value }
                  })}
                />
              </div>
              <div className="form-group">
                <label>Output Type</label>
                <select 
                  className="form-control"
                  value={grabberConfig.tokenGrabber.outputType}
                  onChange={(e) => setGrabberConfig({
                    ...grabberConfig,
                    tokenGrabber: { ...grabberConfig.tokenGrabber, outputType: e.target.value }
                  })}
                >
                  <option value="py">Python (.py)</option>
                  <option value="exe">Executable (.exe)</option>
                  <option value="both">Both</option>
                </select>
              </div>
              <button className="btn" onClick={createTokenGrabber} disabled={loading}>
                {loading ? 'Creating...' : 'Create Token Grabber'}
              </button>
              <p style={{ marginTop: '10px', fontSize: '0.85rem', opacity: 0.7 }}>
                Grabs Discord tokens from browsers and Discord clients
              </p>
            </div>

            {/* IP Grabber */}
            <div className="dashboard-card">
              <div className="card-header">
                <h2>🌐 IP Grabber</h2>
              </div>
              <div className="form-group">
                <label>Output Type</label>
                <select 
                  className="form-control"
                  value={grabberConfig.ipGrabber.grabType}
                  onChange={(e) => setGrabberConfig({
                    ...grabberConfig,
                    ipGrabber: { ...grabberConfig.ipGrabber, grabType: e.target.value }
                  })}
                >
                  <option value="html">HTML File</option>
                  <option value="url">URL Instructions</option>
                  <option value="both">Both</option>
                </select>
              </div>
              <button className="btn" onClick={createIPGrabber} disabled={loading}>
                {loading ? 'Creating...' : 'Create IP Grabber'}
              </button>
              <p style={{ marginTop: '10px', fontSize: '0.85rem', opacity: 0.7 }}>
                Captures IP, location, browser info. Host the HTML and share the link.
              </p>
            </div>

            {/* Info Grabber */}
            <div className="dashboard-card">
              <div className="card-header">
                <h2>📊 Information Grabber</h2>
              </div>
              <div className="form-group">
                <label>Filename</label>
                <input
                  type="text"
                  className="form-control"
                  placeholder="info_grabber"
                  value={grabberConfig.infoGrabber.filename}
                  onChange={(e) => setGrabberConfig({
                    ...grabberConfig,
                    infoGrabber: { ...grabberConfig.infoGrabber, filename: e.target.value }
                  })}
                />
              </div>
              <div className="form-group">
                <label>Output Type</label>
                <select 
                  className="form-control"
                  value={grabberConfig.infoGrabber.outputType}
                  onChange={(e) => setGrabberConfig({
                    ...grabberConfig,
                    infoGrabber: { ...grabberConfig.infoGrabber, outputType: e.target.value }
                  })}
                >
                  <option value="py">Python (.py)</option>
                  <option value="exe">Executable (.exe)</option>
                  <option value="both">Both</option>
                </select>
              </div>
              <button className="btn" onClick={createInfoGrabber} disabled={loading}>
                {loading ? 'Creating...' : 'Create Info Grabber'}
              </button>
              <p style={{ marginTop: '10px', fontSize: '0.85rem', opacity: 0.7 }}>
                Complete system info + Discord tokens + network data
              </p>
            </div>

            {/* QR Grabber */}
            <div className="dashboard-card">
              <div className="card-header">
                <h2>📱 QR Code Grabber</h2>
              </div>
              <button className="btn" onClick={createQRGrabber} disabled={loading}>
                {loading ? 'Creating...' : 'Create QR Grabber'}
              </button>
              <p style={{ marginTop: '10px', fontSize: '0.85rem', opacity: 0.7 }}>
                Fake Discord QR login page. Captures visitor info when QR is scanned.
              </p>
            </div>
          </div>
        </div>
      )}

      {/* Operations Tab */}
      {activeTab === 'operations' && (
        <div className="dashboard-card">
          <div className="card-header">
            <h2>🔄 Active Operations</h2>
          </div>
          {activeOperations.length === 0 ? (
            <p style={{ textAlign: 'center', opacity: 0.6, padding: '20px' }}>
              No active operations
            </p>
          ) : (
            <div className="operations-list">
              {activeOperations.map(([id, op]) => (
                <div key={id} className="operation-item">
                  <div>
                    <div><strong>{op.type}</strong></div>
                    <div style={{ fontSize: '0.85rem', opacity: 0.7 }}>{op.message}</div>
                    {op.total > 0 && (
                      <div className="progress-bar" style={{ marginTop: '8px' }}>
                        <div 
                          className="progress-fill" 
                          style={{ width: `${(op.progress / op.total) * 100}%` }}
                        ></div>
                      </div>
                    )}
                    <div style={{ fontSize: '0.8rem', marginTop: '5px' }}>
                      {op.progress}/{op.total}
                    </div>
                  </div>
                  <div>
                    <span className={`status ${op.status}`}>{op.status}</span>
                    {op.status === 'running' && (
                      <button 
                        className="btn btn-danger" 
                        style={{ marginTop: '10px', padding: '5px 10px', fontSize: '0.8rem' }}
                        onClick={() => stopOperation(id)}
                      >
                        Stop
                      </button>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Statistics Tab */}
      {activeTab === 'stats' && dashboardStats && (
        <div className="dashboard-grid">
          <div className="dashboard-card">
            <div className="card-header">
              <h2>📊 Dashboard Statistics</h2>
            </div>
            <div className="stats-grid">
              <div className="stat-box">
                <div className="value">{dashboardStats.total_operations || 0}</div>
                <div className="label">Total Operations</div>
              </div>
              <div className="stat-box">
                <div className="value" style={{ color: '#0f0' }}>
                  {dashboardStats.successful_operations || 0}
                </div>
                <div className="label">Successful</div>
              </div>
              <div className="stat-box">
                <div className="value" style={{ color: '#f00' }}>
                  {dashboardStats.failed_operations || 0}
                </div>
                <div className="label">Failed</div>
              </div>
              <div className="stat-box">
                <div className="value" style={{ color: '#ff0' }}>
                  {dashboardStats.pending_scheduled_tasks || 0}
                </div>
                <div className="label">Pending Tasks</div>
              </div>
            </div>
          </div>

          <div className="dashboard-card">
            <div className="card-header">
              <h2>🤖 Bot Status</h2>
            </div>
            <div style={{ textAlign: 'center', padding: '20px' }}>
              <div style={{ fontSize: '3rem', marginBottom: '10px' }}>
                {dashboardStats.bot_running ? '🟢' : '🔴'}
              </div>
              <div style={{ fontSize: '1.2rem' }}>
                {dashboardStats.bot_running ? 'Bot Running' : 'Bot Stopped'}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Footer */}
      <div className="footer">
        <p>⚠️ HAZARD DASHBOARD v2.0 - For Educational Purposes Only ⚠️</p>
        <p>Created by Rdimo | Enhanced Dashboard</p>
      </div>
    </div>
  );
}

export default App;
