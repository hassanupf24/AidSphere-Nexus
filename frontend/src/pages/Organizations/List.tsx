import { useState } from 'react';
import { Plus, Search, MapPin } from 'lucide-react';
import { Button, Card, CardBody, CardHeader, Table, TableContainer, Badge, Input } from '../../components/ui';
import { Link } from 'react-router-dom';

const MOCK_ORGS = [
  { id: '1', name: 'Global Health Initiative', type: 'INGO', country: 'Switzerland', active: true, users: 15 },
  { id: '2', name: 'Sudan Relief Action', type: 'Local NGO', country: 'Sudan', active: true, users: 4 },
  { id: '3', name: 'Water for All', type: 'INGO', country: 'UK', active: false, users: 0 },
];

export function OrganizationList() {
  const [searchTerm, setSearchTerm] = useState('');

  const filteredOrgs = MOCK_ORGS.filter(org => 
    org.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    org.country.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div>
      <header className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="page-title">Organizations</h1>
          <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>Manage partnered NGOs and their access levels.</p>
        </div>
        <Link to="/organizations/new">
          <Button icon={<Plus size={18} />}>Add Organization</Button>
        </Link>
      </header>

      <div className="stats-grid" style={{ marginBottom: '2rem' }}>
        <Card>
          <CardBody style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div className="stat-icon blue">
              <span style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>{MOCK_ORGS.length}</span>
            </div>
            <div>
              <div className="stat-label">Total Organizations</div>
              <div style={{ color: 'var(--color-text-muted)', fontSize: 'var(--font-size-sm)' }}>Registered on platform</div>
            </div>
          </CardBody>
        </Card>
        <Card>
          <CardBody style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div className="stat-icon emerald">
              <span style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>
                {MOCK_ORGS.filter(o => o.active).length}
              </span>
            </div>
            <div>
              <div className="stat-label">Active Partners</div>
              <div style={{ color: 'var(--color-text-muted)', fontSize: 'var(--font-size-sm)' }}>Currently participating</div>
            </div>
          </CardBody>
        </Card>
      </div>

      <Card>
        <CardHeader 
          title="Organization Directory" 
          action={
            <div style={{ position: 'relative', width: '250px' }}>
              <Input 
                label="" 
                placeholder="Search by name or country..." 
                value={searchTerm}
                onChange={e => setSearchTerm(e.target.value)}
                style={{ paddingLeft: '2.5rem', margin: 0 }}
              />
              <Search size={16} style={{ position: 'absolute', left: '0.75rem', top: '1rem', color: 'var(--color-text-muted)' }} />
            </div>
          }
        />
        <TableContainer>
          <Table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Type</th>
                <th>Location</th>
                <th>Users</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {filteredOrgs.map(org => (
                <tr key={org.id}>
                  <td style={{ fontWeight: 500 }}>{org.name}</td>
                  <td>{org.type}</td>
                  <td style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                    <MapPin size={14} style={{ color: 'var(--color-text-muted)' }} />
                    {org.country}
                  </td>
                  <td>{org.users}</td>
                  <td><Badge status={org.active ? 'active' : 'inactive'} /></td>
                  <td>
                    <Button variant="secondary" style={{ padding: '0.25rem 0.75rem', fontSize: '0.75rem' }}>Manage</Button>
                  </td>
                </tr>
              ))}
              {filteredOrgs.length === 0 && (
                <tr>
                  <td colSpan={6} style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-text-muted)' }}>
                    No organizations found matching your search.
                  </td>
                </tr>
              )}
            </tbody>
          </Table>
        </TableContainer>
      </Card>
    </div>
  );
}
