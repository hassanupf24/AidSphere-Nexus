export interface OfflineSubmission {
  id: string;
  project_id: string;
  form_type: string;
  data_payload: Record<string, any>;
  gps_latitude?: number;
  gps_longitude?: number;
  timestamp: number;
  sync_status: 'pending' | 'synced' | 'failed';
}

const DB_NAME = 'AidSphereOfflineDB';
const STORE_NAME = 'field_submissions';
const DB_VERSION = 1;

export class IndexedDBService {
  private db: IDBDatabase | null = null;

  async init(): Promise<void> {
    return new Promise((resolve, reject) => {
      const request = indexedDB.open(DB_NAME, DB_VERSION);

      request.onerror = () => {
        console.error('IndexedDB error:', request.error);
        reject(request.error);
      };

      request.onsuccess = () => {
        this.db = request.result;
        resolve();
      };

      request.onupgradeneeded = (event) => {
        const db = (event.target as IDBOpenDBRequest).result;
        if (!db.objectStoreNames.contains(STORE_NAME)) {
          db.createObjectStore(STORE_NAME, { keyPath: 'id' });
        }
      };
    });
  }

  async saveSubmission(submission: OfflineSubmission): Promise<void> {
    if (!this.db) await this.init();
    
    return new Promise((resolve, reject) => {
      const transaction = this.db!.transaction([STORE_NAME], 'readwrite');
      const store = transaction.objectStore(STORE_NAME);
      const request = store.put(submission);

      request.onsuccess = () => resolve();
      request.onerror = () => reject(request.error);
    });
  }

  async getPendingSubmissions(): Promise<OfflineSubmission[]> {
    if (!this.db) await this.init();

    return new Promise((resolve, reject) => {
      const transaction = this.db!.transaction([STORE_NAME], 'readonly');
      const store = transaction.objectStore(STORE_NAME);
      const request = store.getAll();

      request.onsuccess = () => {
        const all = request.result as OfflineSubmission[];
        resolve(all.filter(s => s.sync_status === 'pending' || s.sync_status === 'failed'));
      };
      request.onerror = () => reject(request.error);
    });
  }

  async markAsSynced(id: string): Promise<void> {
    if (!this.db) await this.init();

    return new Promise((resolve, reject) => {
      const transaction = this.db!.transaction([STORE_NAME], 'readwrite');
      const store = transaction.objectStore(STORE_NAME);
      const getRequest = store.get(id);

      getRequest.onsuccess = () => {
        const data = getRequest.result as OfflineSubmission;
        if (data) {
          data.sync_status = 'synced';
          store.put(data);
        }
        resolve();
      };
      getRequest.onerror = () => reject(getRequest.error);
    });
  }
}

export const dbService = new IndexedDBService();
