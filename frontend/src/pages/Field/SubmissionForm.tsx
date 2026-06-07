import React, { useState, useEffect } from 'react';
import { Wifi, WifiOff, Save, MapPin } from 'lucide-react';
import { Button, Card, CardHeader, CardBody, CardFooter, Input } from '../../components/ui';
import { dbService } from '../../services/indexedDB';
import type { OfflineSubmission } from '../../services/indexedDB';

export function SubmissionForm() {
  const [isOnline, setIsOnline] = useState(navigator.onLine);
  const [isSyncing, setIsSyncing] = useState(false);
  const [pendingCount, setPendingCount] = useState(0);

  const [formData, setFormData] = useState({
    headOfHousehold: '',
    familySize: '',
    needs: 'Food',
  });
  const [location, setLocation] = useState<{ lat: number, lng: number } | null>(null);

  useEffect(() => {
    const handleOnline = () => {
      setIsOnline(true);
      autoSync();
    };
    const handleOffline = () => setIsOnline(false);

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);
    
    // Initial load
    refreshPendingCount();

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

  const refreshPendingCount = async () => {
    try {
      const pending = await dbService.getPendingSubmissions();
      setPendingCount(pending.length);
    } catch (e) {
      console.error(e);
    }
  };

  const getLocation = () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition((pos) => {
        setLocation({ lat: pos.coords.latitude, lng: pos.coords.longitude });
      });
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const submission: OfflineSubmission = {
      id: crypto.randomUUID(),
      project_id: 'default-project-id',
      form_type: 'rapid_needs_assessment',
      data_payload: formData,
      gps_latitude: location?.lat,
      gps_longitude: location?.lng,
      timestamp: Date.now(),
      sync_status: 'pending'
    };

    try {
      await dbService.saveSubmission(submission);
      setFormData({ headOfHousehold: '', familySize: '', needs: 'Food' });
      setLocation(null);
      refreshPendingCount();
      
      if (isOnline) {
        autoSync();
      } else {
        alert('Saved offline. Will sync when connection is restored.');
      }
    } catch (error) {
      console.error('Failed to save', error);
      alert('Failed to save submission.');
    }
  };

  const autoSync = async () => {
    if (isSyncing || !isOnline) return;
    setIsSyncing(true);

    try {
      const pending = await dbService.getPendingSubmissions();
      if (pending.length === 0) {
        setIsSyncing(false);
        return;
      }

      console.log(`Syncing ${pending.length} submissions...`);
      // Simulate API delay
      await new Promise(r => setTimeout(r, 1500));

      for (const sub of pending) {
        // Here we would normally make a POST request to our API
        await dbService.markAsSynced(sub.id);
      }
      refreshPendingCount();
    } catch (error) {
      console.error('Sync failed', error);
    } finally {
      setIsSyncing(false);
    }
  };

  return (
    <div style={{ maxWidth: '600px', margin: '0 auto' }}>
      <header className="page-header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="page-title">Field Data Collection</h1>
          <p style={{ color: 'var(--color-text-secondary)', marginTop: '0.25rem' }}>Rapid Needs Assessment Form</p>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <div style={{ 
            display: 'flex', alignItems: 'center', gap: '0.5rem', 
            padding: '0.5rem 1rem', borderRadius: 'var(--radius-full)', 
            backgroundColor: isOnline ? 'var(--color-accent-emerald-light)' : '#fef2f2',
            color: isOnline ? 'var(--color-accent-emerald)' : '#ef4444',
            fontWeight: 500, fontSize: 'var(--font-size-sm)'
          }}>
            {isOnline ? <Wifi size={16} /> : <WifiOff size={16} />}
            {isOnline ? 'Online' : 'Offline Mode'}
          </div>
          {pendingCount > 0 && (
            <div style={{ fontSize: 'var(--font-size-sm)', color: '#f59e0b', fontWeight: 600 }}>
              {pendingCount} Pending Sync{isSyncing ? 'ing...' : ''}
            </div>
          )}
        </div>
      </header>

      <form onSubmit={handleSubmit}>
        <Card>
          <CardHeader title="Survey Information" />
          <CardBody style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
            <Input 
              label="Head of Household Name"
              required
              value={formData.headOfHousehold}
              onChange={e => setFormData({ ...formData, headOfHousehold: e.target.value })}
            />
            
            <Input 
              label="Family Size"
              type="number"
              required
              min="1"
              value={formData.familySize}
              onChange={e => setFormData({ ...formData, familySize: e.target.value })}
            />

            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.375rem' }}>
              <label style={{ fontSize: 'var(--font-size-sm)', fontWeight: 500, color: 'var(--color-text-primary)' }}>
                Primary Needs
              </label>
              <select 
                value={formData.needs}
                onChange={e => setFormData({ ...formData, needs: e.target.value })}
                style={{ 
                  padding: '0.625rem 0.75rem', 
                  borderRadius: 'var(--radius-md)',
                  border: '1px solid var(--color-border)',
                  backgroundColor: 'var(--color-surface)',
                  fontFamily: 'inherit',
                  fontSize: 'var(--font-size-sm)'
                }}
              >
                <option value="Food">Food / Nutrition</option>
                <option value="Water">Water / WASH</option>
                <option value="Medical">Medical / Health</option>
                <option value="Shelter">Shelter</option>
              </select>
            </div>

            <div style={{ marginTop: '1rem', padding: '1rem', backgroundColor: 'var(--color-surface-hover)', borderRadius: 'var(--radius-md)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <p style={{ fontSize: 'var(--font-size-sm)', fontWeight: 500, color: 'var(--color-text-primary)' }}>GPS Coordinates</p>
                <p style={{ fontSize: '0.75rem', color: 'var(--color-text-secondary)' }}>
                  {location ? `${location.lat.toFixed(4)}, ${location.lng.toFixed(4)}` : 'Not captured'}
                </p>
              </div>
              <Button type="button" variant="secondary" icon={<MapPin size={16} />} onClick={getLocation}>
                {location ? 'Update GPS' : 'Capture GPS'}
              </Button>
            </div>
          </CardBody>
          <CardFooter>
            <Button type="submit" icon={<Save size={18} />}>
              Save Submission
            </Button>
          </CardFooter>
        </Card>
      </form>
    </div>
  );
}
