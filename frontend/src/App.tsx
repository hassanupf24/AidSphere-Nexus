import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { Activity, Users, Folder, LayoutDashboard, Target, ShieldAlert, BarChart3, FormInput } from 'lucide-react';

function Dashboard() {
  return (
    <div>
      <header className="page-header">
        <h1 className="page-title">Platform Dashboard</h1>
      </header>
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon blue">
            <Users size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-label">Total Beneficiaries</span>
            <span className="stat-value">12,450</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon emerald">
            <Folder size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-label">Active Projects</span>
            <span className="stat-value">45</span>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon purple">
            <Activity size={24} />
          </div>
          <div className="stat-content">
            <span className="stat-label">Field Submissions</span>
            <span className="stat-value">1,204</span>
          </div>
        </div>
      </div>
    </div>
  );
}

function NavItem({ to, icon: Icon, children }: { to: string, icon: React.ElementType, children: React.ReactNode }) {
  const location = useLocation();
  const isActive = location.pathname === to || (to !== '/' && location.pathname.startsWith(to));
  
  return (
    <Link to={to} className={`nav-item ${isActive ? 'active' : ''}`}>
      <Icon size={20} />
      <span>{children}</span>
    </Link>
  );
}

function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="sidebar-brand">
          <span className="sidebar-brand-icon">AS</span>
          AidSphere
        </div>
        <nav className="nav-menu">
          <NavItem to="/" icon={LayoutDashboard}>Dashboard</NavItem>
          <NavItem to="/analytics" icon={BarChart3}>Analytics</NavItem>
          <NavItem to="/organizations" icon={Users}>Organizations</NavItem>
          <NavItem to="/projects" icon={Folder}>Projects</NavItem>
          <NavItem to="/beneficiaries" icon={Target}>Beneficiaries</NavItem>
          <NavItem to="/field-survey" icon={FormInput}>Field Survey</NavItem>
          <NavItem to="/hitl" icon={ShieldAlert}>HITL Review</NavItem>
        </nav>
      </aside>
      <main className="main-content">
        {children}
      </main>
    </div>
  );
}

import { OrganizationList } from './pages/Organizations/List';
import { OrganizationCreate } from './pages/Organizations/Create';
import { ProjectList } from './pages/Projects/List';
import { ProjectDetail } from './pages/Projects/Detail';
import { BeneficiaryList } from './pages/Beneficiaries/List';
import { HITLReview } from './pages/HITL/Review';
import { AnalyticsDashboard } from './pages/Analytics/Dashboard';
import { SubmissionForm } from './pages/Field/SubmissionForm';

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/organizations" element={<OrganizationList />} />
          <Route path="/organizations/new" element={<OrganizationCreate />} />
          <Route path="/projects" element={<ProjectList />} />
          <Route path="/projects/new" element={<div>Create Project Coming Soon</div>} />
          <Route path="/projects/:id" element={<ProjectDetail />} />
          <Route path="/beneficiaries" element={<BeneficiaryList />} />
          <Route path="/hitl" element={<HITLReview />} />
          <Route path="/analytics" element={<AnalyticsDashboard />} />
          <Route path="/field-survey" element={<SubmissionForm />} />
        </Routes>
      </Layout>
    </Router>
  );
}

export default App;
