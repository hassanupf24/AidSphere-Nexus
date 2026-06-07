import { ArrowLeft, Target, AlertTriangle, CheckCircle, Clock, Users } from 'lucide-react';
import { Button, Card, CardBody, CardHeader, Badge, TableContainer, Table } from '../../components/ui';
import { Link, useParams } from 'react-router-dom';

const MOCK_PROJECT = { 
  id: '1', 
  name: 'Khartoum Emergency Food Relief', 
  status: 'active', 
  budget: 500000, 
  spent: 350000, 
  beneficiaries: 12000, 
  end_date: '2026-12-31',
  description: 'Emergency food distribution to IDPs in Khartoum state focusing on severely malnourished children and pregnant women.',
  sdgs: [2, 3]
};

const MOCK_MILESTONES = [
  { id: 'm1', name: 'Procure Food Rations', status: 'completed', date: '2026-03-01', risk: 0.1 },
  { id: 'm2', name: 'Establish Distribution Centers', status: 'active', date: '2026-06-15', risk: 0.4 },
  { id: 'm3', name: 'Phase 1 Distribution', status: 'pending', date: '2026-09-01', risk: 0.8 },
];

export function ProjectDetail() {
  useParams(); // Consume to prevent unused, or remove later
  // In a real app, we'd fetch project `id` from the API.
  const project = MOCK_PROJECT;

  return (
    <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
      <header className="page-header" style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '2rem' }}>
        <Link to="/projects">
          <Button variant="secondary" icon={<ArrowLeft size={18} />} style={{ padding: '0.5rem' }} aria-label="Go back" />
        </Link>
        <div style={{ flex: 1 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <h1 className="page-title" style={{ fontSize: 'var(--font-size-2xl)', margin: 0 }}>{project.name}</h1>
            <Badge status={project.status} />
          </div>
          <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>{project.description}</p>
        </div>
        <Button>Edit Project</Button>
      </header>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '1.5rem', marginBottom: '2rem' }}>
        <Card>
          <CardBody style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div className="stat-icon emerald">
              <Target size={24} />
            </div>
            <div>
              <div className="stat-label">Budget Spent</div>
              <div style={{ fontSize: 'var(--font-size-xl)', fontWeight: 'bold' }}>
                ${project.spent.toLocaleString()} / ${project.budget.toLocaleString()}
              </div>
            </div>
          </CardBody>
        </Card>
        
        <Card>
          <CardBody style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div className="stat-icon purple">
              <Users size={24} />
            </div>
            <div>
              <div className="stat-label">Beneficiaries Reached</div>
              <div style={{ fontSize: 'var(--font-size-xl)', fontWeight: 'bold' }}>
                {project.beneficiaries.toLocaleString()}
              </div>
            </div>
          </CardBody>
        </Card>

        <Card>
          <CardBody style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div className="stat-icon blue">
              <Clock size={24} />
            </div>
            <div>
              <div className="stat-label">Time Remaining</div>
              <div style={{ fontSize: 'var(--font-size-xl)', fontWeight: 'bold' }}>
                6 Months
              </div>
            </div>
          </CardBody>
        </Card>
      </div>

      <Card>
        <CardHeader title="Milestones & Risk Analysis" />
        <TableContainer>
          <Table>
            <thead>
              <tr>
                <th>Milestone</th>
                <th>Status</th>
                <th>Target Date</th>
                <th>AI Risk Score</th>
              </tr>
            </thead>
            <tbody>
              {MOCK_MILESTONES.map(m => (
                <tr key={m.id}>
                  <td style={{ fontWeight: 500 }}>{m.name}</td>
                  <td><Badge status={m.status} /></td>
                  <td>{new Date(m.date).toLocaleDateString()}</td>
                  <td>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      {m.risk > 0.7 ? <AlertTriangle size={16} color="#ef4444" /> : <CheckCircle size={16} color="#10b981" />}
                      <span style={{ 
                        color: m.risk > 0.7 ? '#ef4444' : m.risk > 0.3 ? '#eab308' : '#10b981',
                        fontWeight: 600
                      }}>
                        {(m.risk * 100).toFixed(0)}%
                      </span>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </Table>
        </TableContainer>
      </Card>
    </div>
  );
}
