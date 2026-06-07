import { useState } from 'react';
import { Plus, Search, Calendar, DollarSign, Users } from 'lucide-react';
import { Button, Card, CardBody, Badge, Input } from '../../components/ui';
import { Link } from 'react-router-dom';

const MOCK_PROJECTS = [
  { id: '1', name: 'Khartoum Emergency Food Relief', status: 'active', budget: 500000, spent: 350000, beneficiaries: 12000, end_date: '2026-12-31' },
  { id: '2', name: 'Darfur Water Sanitation', status: 'critical', budget: 250000, spent: 230000, beneficiaries: 5000, end_date: '2026-08-15' },
  { id: '3', name: 'Port Sudan Medical Supply', status: 'pending', budget: 100000, spent: 0, beneficiaries: 0, end_date: '2027-01-01' },
];

export function ProjectList() {
  const [searchTerm, setSearchTerm] = useState('');

  const filteredProjects = MOCK_PROJECTS.filter(p => 
    p.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div>
      <header className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="page-title">Projects</h1>
          <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>Track programmatic activities, budgets, and milestones.</p>
        </div>
        <Link to="/projects/new">
          <Button icon={<Plus size={18} />}>Create Project</Button>
        </Link>
      </header>

      <div style={{ marginBottom: '2rem', display: 'flex', alignItems: 'center' }}>
         <div style={{ position: 'relative', width: '300px' }}>
          <Input 
            label="" 
            placeholder="Search projects..." 
            value={searchTerm}
            onChange={e => setSearchTerm(e.target.value)}
            style={{ paddingLeft: '2.5rem', margin: 0 }}
          />
          <Search size={16} style={{ position: 'absolute', left: '0.75rem', top: '1rem', color: 'var(--color-text-muted)' }} />
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(350px, 1fr))', gap: '1.5rem' }}>
        {filteredProjects.map(project => {
          const budgetPercent = (project.spent / project.budget) * 100;
          
          return (
            <Card key={project.id} style={{ display: 'flex', flexDirection: 'column' }}>
              <CardBody style={{ flex: 1 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '1rem' }}>
                  <h3 style={{ fontSize: 'var(--font-size-lg)', fontWeight: 600, color: 'var(--color-text-primary)' }}>
                    <Link to={`/projects/${project.id}`} style={{ textDecoration: 'none', color: 'inherit' }}>
                      {project.name}
                    </Link>
                  </h3>
                  <Badge status={project.status} />
                </div>
                
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', marginBottom: '1.5rem' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--color-text-secondary)', fontSize: 'var(--font-size-sm)' }}>
                    <DollarSign size={16} />
                    <span>${project.spent.toLocaleString()} / ${project.budget.toLocaleString()}</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--color-text-secondary)', fontSize: 'var(--font-size-sm)' }}>
                    <Users size={16} />
                    <span>{project.beneficiaries.toLocaleString()} Target Beneficiaries</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--color-text-secondary)', fontSize: 'var(--font-size-sm)' }}>
                    <Calendar size={16} />
                    <span>Ends {new Date(project.end_date).toLocaleDateString()}</span>
                  </div>
                </div>

                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', marginBottom: '0.25rem', color: 'var(--color-text-secondary)' }}>
                    <span>Budget Utilization</span>
                    <span>{budgetPercent.toFixed(1)}%</span>
                  </div>
                  <div style={{ width: '100%', height: '6px', backgroundColor: 'var(--color-border)', borderRadius: '999px', overflow: 'hidden' }}>
                    <div 
                      style={{ 
                        height: '100%', 
                        width: `${budgetPercent}%`, 
                        backgroundColor: budgetPercent > 90 ? '#ef4444' : 'var(--color-brand)',
                        transition: 'width 1s ease-in-out'
                      }} 
                    />
                  </div>
                </div>
              </CardBody>
              <div style={{ padding: '1rem 1.5rem', borderTop: '1px solid var(--color-border)', backgroundColor: 'var(--color-surface-hover)' }}>
                <Link to={`/projects/${project.id}`}>
                  <Button variant="secondary" style={{ width: '100%' }}>View Dashboard</Button>
                </Link>
              </div>
            </Card>
          );
        })}
        {filteredProjects.length === 0 && (
          <div style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '4rem', color: 'var(--color-text-muted)' }}>
            No projects found matching your search.
          </div>
        )}
      </div>
    </div>
  );
}
