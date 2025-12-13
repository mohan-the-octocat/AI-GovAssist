import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import LoginPage from './pages/auth/login';
import DashboardLayout from './layouts/DashboardLayout';
import SchemesPage from './pages/schemes';
import DashboardPage from './pages/dashboard';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/auth/login" element={<LoginPage />} />

        <Route path="/" element={<DashboardLayout />}>
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard" element={<DashboardPage />} />
          <Route path="schemes" element={<SchemesPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
