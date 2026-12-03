import {useEffect,useState} from 'react';
const API=import.meta.env.VITE_API_BASE_URL||'http://127.0.0.1:8000';
export default function App(){
 const [status,setStatus]=useState('Checking…');
 const [error,setError]=useState('');
 useEffect(()=>{fetch(API+'/health').then(r=>r.json()).then(x=>setStatus(x.status)).catch(()=>{setStatus('Unavailable');setError('Start the FastAPI backend, then refresh this page.');});},[]);
 return <main><header><p>ACCOUNTS PAYABLE · CONTROL CENTER</p><h1>Invoice reconciliation</h1><span>Supplier document verification and exception review</span></header>
 <section><article><small>Backend status</small><h2>{status}</h2></article><article><small>Approval policy</small><h2>Human review required</h2></article></section>
 {error&&<p className="error">{error}</p>}<article className="panel"><h2>Getting started</h2><p>Use the interactive API documentation to create supplier, PO, GRN and invoice records.</p><a href={API+'/docs'}>Open FastAPI documentation →</a></article>
 <footer>This starter prepares reconciliation recommendations. It does not authorize or initiate payments.</footer></main>;
}
