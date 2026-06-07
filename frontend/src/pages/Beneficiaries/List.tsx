import { useState } from 'react';
import { Search, Filter, AlertTriangle } from 'lucide-react';
import { Button, Card, CardHeader, TableContainer, Table, Badge, Input } from '../../components/ui';

const MOCK_BENEFICIARIES = [
  { id: '1', masked_name: 'A*** M***', gender: 'Female', age: 34, location: 'Khartoum', status: 'IDP', vulnerability: 'Critical', score: 0.92 },
  { id: '2', masked_name: 'Y*** S***', gender: 'Male', age: 12, location: 'Darfur', status: 'Refugee', vulnerability: 'High', score: 0.78 },
  { id: '3', masked_name: 'F*** H***', gender: 'Female', age: 65, location: 'Port Sudan', status: 'Host Community', vulnerability: 'Medium', score: 0.45 },
];

export function BeneficiaryList() {
  const [searchTerm, setSearchTerm] = useState('');

  return (
    <div>
      <header className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="page-title">Beneficiary Targeting</h1>
          <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>View registered beneficiaries and their AI-assessed vulnerability clusters.</p>
        </div>
      </header>

      <div style={{ display: 'flex', gap: '1rem', marginBottom: '2rem' }}>
        <div style={{ position: 'relative', flex: 1, maxWidth: '400px' }}>
          <Input 
            label="" 
            placeholder="Search by ID or location..." 
            value={searchTerm}
            onChange={e => setSearchTerm(e.target.value)}
            style={{ paddingLeft: '2.5rem', margin: 0 }}
          />
          <Search size={16} style={{ position: 'absolute', left: '0.75rem', top: '1rem', color: 'var(--color-text-muted)' }} />
        </div>
        <Button variant="secondary" icon={<Filter size={16} />}>Filters</Button>
      </div>

      <Card>
        <CardHeader title="Beneficiary Registry" />
        <TableContainer>
          <Table>
            <thead>
              <tr>
                <th>Masked Name</th>
                <th>Demographics</th>
                <th>Location</th>
                <th>Status</th>
                <th>AI Vulnerability</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {MOCK_BENEFICIARIES.map(ben => (
                <tr key={ben.id}>
                  <td style={{ fontWeight: 500, fontFamily: 'monospace' }}>{ben.masked_name}</td>
                  <td>{ben.gender}, {ben.age}</td>
                  <td>{ben.location}</td>
                  <td>{ben.status}</td>
                  <td>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      {ben.score > 0.8 && <AlertTriangle size={14} color="#ef4444" />}
                      <Badge status={ben.vulnerability} />
                      <span style={{ fontSize: '0.75rem', color: 'var(--color-text-secondary)' }}>({(ben.score * 100).toFixed(0)}%)</span>
                    </div>
                  </td>
                  <td>
                    <Button variant="secondary" style={{ padding: '0.25rem 0.75rem', fontSize: '0.75rem' }}>View Details</Button>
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
