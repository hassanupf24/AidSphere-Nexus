import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer, LineChart, Line, PieChart, Pie, Cell } from 'recharts';
import { Card, CardHeader, CardBody } from '../../components/ui';

const VULNERABILITY_DATA = [
  { region: 'Khartoum', critical: 4000, high: 3000, medium: 2000 },
  { region: 'Darfur', critical: 6000, high: 2000, medium: 1000 },
  { region: 'Port Sudan', critical: 1000, high: 4000, medium: 5000 },
];

const SUBMISSION_DATA = [
  { month: 'Jan', submissions: 120 },
  { month: 'Feb', submissions: 300 },
  { month: 'Mar', submissions: 450 },
  { month: 'Apr', submissions: 400 },
  { month: 'May', submissions: 600 },
  { month: 'Jun', submissions: 800 },
];

const BUDGET_DATA = [
  { name: 'Spent', value: 750000 },
  { name: 'Remaining', value: 250000 },
];
const COLORS = ['#3b82f6', '#e2e8f0'];

export function AnalyticsDashboard() {
  return (
    <div>
      <header className="page-header">
        <h1 className="page-title">Analytics & Insights</h1>
        <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>
          Platform-wide metrics and AI-driven data visualizations.
        </p>
      </header>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '1.5rem', marginBottom: '1.5rem' }}>
        
        <Card style={{ gridColumn: '1 / -1' }}>
          <CardHeader title="Regional Vulnerability Distribution" />
          <CardBody style={{ height: '350px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={VULNERABILITY_DATA} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="var(--color-border)" />
                <XAxis dataKey="region" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <RechartsTooltip cursor={{ fill: 'var(--color-surface-hover)' }} />
                <Bar dataKey="critical" stackId="a" fill="#ef4444" radius={[0, 0, 4, 4]} />
                <Bar dataKey="high" stackId="a" fill="#f59e0b" />
                <Bar dataKey="medium" stackId="a" fill="#10b981" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </CardBody>
        </Card>

        <Card>
          <CardHeader title="Field Submissions Over Time" />
          <CardBody style={{ height: '300px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={SUBMISSION_DATA} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="var(--color-border)" />
                <XAxis dataKey="month" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <RechartsTooltip />
                <Line type="monotone" dataKey="submissions" stroke="var(--color-brand)" strokeWidth={3} dot={{ r: 4 }} activeDot={{ r: 6 }} />
              </LineChart>
            </ResponsiveContainer>
          </CardBody>
        </Card>

        <Card>
          <CardHeader title="Global Budget Utilization" />
          <CardBody style={{ height: '300px', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={BUDGET_DATA}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  fill="#8884d8"
                  paddingAngle={5}
                  dataKey="value"
                >
                  {BUDGET_DATA.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <RechartsTooltip />
              </PieChart>
            </ResponsiveContainer>
            <div style={{ display: 'flex', gap: '1.5rem', marginTop: '1rem' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <div style={{ width: '12px', height: '12px', borderRadius: '50%', backgroundColor: COLORS[0] }} />
                <span style={{ fontSize: 'var(--font-size-sm)', color: 'var(--color-text-secondary)' }}>Spent (75%)</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <div style={{ width: '12px', height: '12px', borderRadius: '50%', backgroundColor: COLORS[1] }} />
                <span style={{ fontSize: 'var(--font-size-sm)', color: 'var(--color-text-secondary)' }}>Remaining (25%)</span>
              </div>
            </div>
          </CardBody>
        </Card>

      </div>
    </div>
  );
}
