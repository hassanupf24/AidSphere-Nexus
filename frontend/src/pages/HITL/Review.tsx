import { CheckCircle, XCircle, AlertTriangle, User, FileText } from 'lucide-react';
import { Button, Card, CardBody, CardHeader, Badge } from '../../components/ui';

export function HITLReview() {
  return (
    <div style={{ maxWidth: '900px', margin: '0 auto' }}>
      <header className="page-header">
        <h1 className="page-title">Human-in-the-Loop (HITL) Review</h1>
        <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>
          Review and validate high-confidence AI flags and vulnerability assessments.
        </p>
      </header>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
        
        <Card style={{ borderLeft: '4px solid #ef4444' }}>
          <CardHeader 
            title="Beneficiary Assessment Override" 
            action={<Badge status="critical">Critical Vulnerability</Badge>}
          />
          <CardBody>
            <div style={{ display: 'flex', gap: '2rem', marginBottom: '1.5rem' }}>
              <div style={{ flex: 1 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem', color: 'var(--color-text-secondary)' }}>
                  <User size={16} />
                  <span style={{ fontWeight: 500, color: 'var(--color-text-primary)' }}>Masked ID: A*** M***</span>
                </div>
                <p style={{ fontSize: 'var(--font-size-sm)', color: 'var(--color-text-secondary)' }}>
                  AI assigned a Vulnerability Score of <strong>0.92 (Critical)</strong> due to <em>"Female-headed household, Age &gt; 60, No Income"</em>.
                </p>
              </div>
              <div style={{ width: '250px', backgroundColor: '#fef2f2', padding: '1rem', borderRadius: 'var(--radius-md)' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#b91c1c', fontWeight: 600, marginBottom: '0.5rem' }}>
                  <AlertTriangle size={16} />
                  Bias Flag Detected
                </div>
                <p style={{ fontSize: '0.75rem', color: '#991b1b' }}>
                  Model confidence is lower (65%) for this specific demographic slice in this region. Human validation requested.
                </p>
              </div>
            </div>
            
            <div style={{ display: 'flex', gap: '1rem', justifyContent: 'flex-end', borderTop: '1px solid var(--color-border)', paddingTop: '1.5rem' }}>
              <Button variant="danger" icon={<XCircle size={16} />}>Override & Lower Score</Button>
              <Button icon={<CheckCircle size={16} />}>Approve Assessment</Button>
            </div>
          </CardBody>
        </Card>

        <Card style={{ borderLeft: '4px solid #eab308' }}>
          <CardHeader 
            title="Field Data Anomaly" 
            action={<Badge status="pending">Data Quality Flag</Badge>}
          />
          <CardBody>
            <div style={{ display: 'flex', gap: '2rem', marginBottom: '1.5rem' }}>
              <div style={{ flex: 1 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem', color: 'var(--color-text-secondary)' }}>
                  <FileText size={16} />
                  <span style={{ fontWeight: 500, color: 'var(--color-text-primary)' }}>Form: Post-Distribution Monitoring</span>
                </div>
                <p style={{ fontSize: 'var(--font-size-sm)', color: 'var(--color-text-secondary)' }}>
                  AI detected a severe anomaly in field <strong>"family_size"</strong>. Expected value &lt; 15, Actual value: <strong>150</strong>.
                </p>
              </div>
            </div>
            
            <div style={{ display: 'flex', gap: '1rem', justifyContent: 'flex-end', borderTop: '1px solid var(--color-border)', paddingTop: '1.5rem' }}>
              <Button variant="secondary" icon={<XCircle size={16} />}>Reject Submission</Button>
              <Button icon={<CheckCircle size={16} />}>Acknowledge & Force Accept</Button>
            </div>
          </CardBody>
        </Card>

      </div>
    </div>
  );
}
