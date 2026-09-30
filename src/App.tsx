import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import TaskConstellation from './pages/TaskConstellation';
import TeamOrbit from './pages/TeamOrbit';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/task-constellation" element={<TaskConstellation />} />
        <Route path="/team-orbit" element={<TeamOrbit />} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </Router>
  );
}

export default App;
