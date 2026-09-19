import { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { mockDirectorApi } from './api/mockDirectorApi';

function App() {
  const [snapshot, setSnapshot] = useState<any>();
  useEffect(() => { mockDirectorApi.getSnapshot().then(setSnapshot); }, []);
  return <main><h1>NAS Storage Director Toolkit</h1><p>Mock-only capacity read model.</p>
    {snapshot?.pools.map((pool: any) => <article key={pool.name}><h2>{pool.name}</h2><p>{pool.path} · {pool.writable ? 'writable' : 'read-only'}</p></article>)}
  </main>;
}
createRoot(document.getElementById('root')!).render(<App />);
