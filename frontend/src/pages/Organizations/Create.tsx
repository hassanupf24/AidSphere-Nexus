import React, { useState } from 'react';
import { ArrowLeft, Save } from 'lucide-react';
import { Button, Card, CardBody, CardFooter, CardHeader, Input } from '../../components/ui';
import { Link, useNavigate } from 'react-router-dom';

export function OrganizationCreate() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    name: '',
    name_ar: '',
    org_type: 'INGO',
    country: '',
    region: '',
    description: '',
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // Simulate API call
    console.log('Submitting:', formData);
    setTimeout(() => {
      navigate('/organizations');
    }, 500);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }));
  };

  return (
    <div style={{ maxWidth: '800px', margin: '0 auto' }}>
      <header className="page-header" style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
        <Link to="/organizations">
          <Button variant="secondary" icon={<ArrowLeft size={18} />} style={{ padding: '0.5rem' }} aria-label="Go back" />
        </Link>
        <div>
          <h1 className="page-title" style={{ fontSize: 'var(--font-size-2xl)' }}>Register New Organization</h1>
          <p style={{ color: 'var(--color-text-secondary)' }}>Add a new NGO or partner to the platform.</p>
        </div>
      </header>

      <form onSubmit={handleSubmit}>
        <Card>
          <CardHeader title="Organization Details" />
          <CardBody style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1.5rem' }}>
            <Input 
              label="Organization Name (English) *"
              name="name"
              required
              placeholder="e.g. Red Cross"
              value={formData.name}
              onChange={handleChange}
            />
            <Input 
              label="Organization Name (Arabic)"
              name="name_ar"
              placeholder="e.g. الصليب الأحمر"
              value={formData.name_ar}
              onChange={handleChange}
              dir="rtl"
            />
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.375rem', marginBottom: '1rem' }}>
              <label style={{ fontSize: 'var(--font-size-sm)', fontWeight: 500, color: 'var(--color-text-primary)' }}>
                Organization Type *
              </label>
              <select 
                name="org_type"
                required
                value={formData.org_type}
                onChange={handleChange}
                style={{ 
                  padding: '0.625rem 0.75rem', 
                  borderRadius: 'var(--radius-md)',
                  border: '1px solid var(--color-border)',
                  backgroundColor: 'var(--color-surface)',
                  fontFamily: 'inherit',
                  fontSize: 'var(--font-size-sm)'
                }}
              >
                <option value="INGO">International NGO</option>
                <option value="Local NGO">Local NGO</option>
                <option value="UN Agency">UN Agency</option>
                <option value="Government">Government Body</option>
              </select>
            </div>

            <Input 
              label="Country of Operation *"
              name="country"
              required
              placeholder="e.g. Sudan"
              value={formData.country}
              onChange={handleChange}
            />

            <div style={{ gridColumn: '1 / -1' }}>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.375rem', marginBottom: '1rem' }}>
                <label style={{ fontSize: 'var(--font-size-sm)', fontWeight: 500, color: 'var(--color-text-primary)' }}>
                  Description
                </label>
                <textarea 
                  name="description"
                  rows={4}
                  placeholder="Brief summary of the organization's mission..."
                  value={formData.description}
                  onChange={handleChange}
                  style={{ 
                    padding: '0.625rem 0.75rem', 
                    borderRadius: 'var(--radius-md)',
                    border: '1px solid var(--color-border)',
                    backgroundColor: 'var(--color-surface)',
                    fontFamily: 'inherit',
                    fontSize: 'var(--font-size-sm)',
                    resize: 'vertical'
                  }}
                />
              </div>
            </div>
          </CardBody>
          <CardFooter>
            <Link to="/organizations">
              <Button type="button" variant="secondary">Cancel</Button>
            </Link>
            <Button type="submit" icon={<Save size={18} />}>Save Organization</Button>
          </CardFooter>
        </Card>
      </form>
    </div>
  );
}
