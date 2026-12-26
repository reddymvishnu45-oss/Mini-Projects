import React, { useEffect, useMemo, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import './styles.css';

const icons = {
  wallet: <><rect x="3" y="5" width="18" height="15" rx="3"/><path d="M3 8 17 3v2M21 11h-5a2 2 0 0 0 0 4h5"/></>,
  grid: <><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></>,
  list: <><path d="M8 6h13M8 12h13M8 18h13M3 6h1M3 12h1M3 18h1"/></>,
  chart: <><path d="M3 3v18h18M8 16v-4M13 16V7M18 16v-7"/></>,
  plus: <path d="M12 5v14M5 12h14"/>,
  search: <><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/></>,
  download: <><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></>,
  edit: <><path d="m15 5 4 4M4 20l4-1 12-12-4-4L4 15Z"/></>,
  trash: <><path d="M3 6h18M9 6V3h6v3M6 6l1 15h10l1-15M10 10v7M14 10v7"/></>,
  x: <path d="m6 6 12 12M18 6 6 18"/>,
  calendar: <><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></>,
  arrow: <path d="M5 12h14m-6-6 6 6-6 6"/>,
  receipt: <><path d="M6 3 9 5l3-2 3 2 3-2v18l-3-2-3 2-3-2-3 2ZM9 10h6M9 14h6"/></>
};
function Icon({name, size=20}) {return <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">{icons[name]}</svg>}
const categories = ['Food','Travel','Shopping','Education','Health','Entertainment','Bills','Other'];
const colors = ['#427b64','#d8a65b','#839da5','#b394b9','#d27c6c','#91ab71','#6e82ba','#9c9b92'];
const colorFor = c => colors[Math.max(0,categories.indexOf(c)) % colors.length];
const paise = item => Math.round(Number(item.amount)*100);
const sum = items => items.reduce((a,item)=>a+paise(item),0);
const money = cents => (cents/100).toLocaleString('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:2});
function today(){const d=new Date();return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')}
const empty = () => ({title:'',amount:'',category:'Food',date:today()});
const readableDate = s => new Date(s+'T12:00:00').toLocaleDateString('en-IN',{day:'numeric',month:'short',year:'numeric'});
function aggregate(items,key){const totals=new Map();items.forEach(e=>{const k=key(e);totals.set(k,(totals.get(k)||0)+paise(e))});return [...totals].map(([name,total])=>({name,total}));}
async function api(path,options={}){
  const response=await fetch('/api'+path,{...options,headers:{'Content-Type':'application/json',...options.headers}});
  if(!response.ok){let data;try{data=await response.json()}catch{};throw new Error(typeof data?.detail==='string'?data.detail:Array.isArray(data?.detail)?data.detail.map(x=>x.loc.at(-1)+': '+x.msg).join('; '):'Request failed ('+response.status+'). Check that the API is running.');}
  return response.status===204?null:response.json();
}
function App(){
  const [items,setItems]=useState([]),[loading,setLoading]=useState(true),[error,setError]=useState(''),[notice,setNotice]=useState('');
  const [page,setPage]=useState('Overview'),[period,setPeriod]=useState('all'),[category,setCategory]=useState('all'),[search,setSearch]=useState('');
  const [form,setForm]=useState(null),[editing,setEditing]=useState(null),[saving,setSaving]=useState(false),[formError,setFormError]=useState('');
  const [deleting,setDeleting]=useState(null),[deleteError,setDeleteError]=useState('');
  const dialog=useRef(null);
  async function load(){setLoading(true);setError('');try{setItems(await api('/expenses'))}catch(e){setError(e.message)}finally{setLoading(false)}}
  useEffect(()=>{load()},[]);
  useEffect(()=>{if((form||deleting)&&dialog.current&&!dialog.current.open)dialog.current.showModal();else if(!form&&!deleting&&dialog.current?.open)dialog.current.close()},[form,deleting]);
  const months=[...new Set([today().slice(0,7),...items.map(x=>x.date.slice(0,7))])].sort().reverse();
  const selected=useMemo(()=>items.filter(e=>(period==='all'||e.date.startsWith(period))&&(category==='all'||e.category===category)&&(!search||[e.title,e.category,e.date].some(x=>x.toLowerCase().includes(search.toLowerCase())))),[items,period,category,search]);
  const total=sum(selected), groups=aggregate(selected,e=>e.category).sort((a,b)=>b.total-a.total), monthly=aggregate(selected,e=>e.date.slice(0,7)).sort((a,b)=>a.name.localeCompare(b.name));
  const allCategories=[...new Set([...categories,...items.map(x=>x.category)])];
  function openForm(item=null){setEditing(item?.id??null);setForm(item?{title:item.title,amount:item.amount,category:item.category,date:item.date}:empty());setFormError('');setNotice('')}
  function closeDialog(){if(!saving){setForm(null);setDeleting(null);setDeleteError('')}}
  async function save(e){e.preventDefault();setSaving(true);setFormError('');try{const result=await api('/expenses'+(editing?'/'+editing:''),{method:editing?'PUT':'POST',body:JSON.stringify(form)});setItems(prev=>[...prev.filter(x=>x.id!==result.id),result].sort((a,b)=>b.date.localeCompare(a.date)||b.id-a.id));setNotice(editing?'Expense updated.':'Expense added.');setForm(null)}catch(e){setFormError(e.message)}finally{setSaving(false)}}
  async function remove(){setSaving(true);setDeleteError('');try{await api('/expenses/'+deleting.id,{method:'DELETE'});setItems(prev=>prev.filter(x=>x.id!==deleting.id));setDeleting(null);setNotice('Expense deleted.')}catch(e){setDeleteError(e.message)}finally{setSaving(false)}}
  function exportCsv(){
    const enc=v=>'"'+String(v).replace(/^[\s]*[=+\-@]/,m=>"'"+m).replaceAll('"','""')+'"';
    const csv=[['ID','Title','Amount (INR)','Category','Date'],...selected.map(e=>[e.id,e.title,e.amount,e.category,e.date])].map(row=>row.map(enc).join(',')).join('\r\n');
    const url=URL.createObjectURL(new Blob(['\ufeff',csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='expenses.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  function changePage(next){setPage(next)}
  const max=Math.max(1,...monthly.map(m=>m.total));
  let offset=0;
  const gradient=groups.map(g=>{const start=offset;offset+=g.total/total*100;return colorFor(g.name)+' '+start+'% '+offset+'%'}).join(',');
  return <div className="shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-icon"><Icon name="wallet" size={24}/></div><div>Ledger<span>PERSONAL FINANCE</span></div></div>
      <nav aria-label="Main navigation">{[['Overview','grid'],['Transactions','list'],['Reports','chart']].map(([label,icon])=><button key={label} className={page===label?'nav active':'nav'} onClick={()=>changePage(label)}><Icon name={icon}/>{label}</button>)}</nav>
      <div className="sidebar-bottom"><div className="status-dot"/> Local workspace <small>SQLite · INR</small></div>
    </aside>
    <main className="main">
      <header className="top"><div><p className="eyebrow">MY FINANCES</p><h1>{page}</h1><p className="subtitle">{page==='Overview'?'A clear picture of where your money goes.':page==='Transactions'?'Manage and review your recorded expenses.':'Understand your spending patterns.'}</p></div><button className="primary" onClick={()=>openForm()}><Icon name="plus"/> Add expense</button></header>
      {error&&<div className="alert error" role="alert">{error} <button onClick={load}>Retry</button></div>}{notice&&<div className="alert success" role="status">{notice}<button aria-label="Dismiss notification" onClick={()=>setNotice('')}><Icon name="x" size={16}/></button></div>}
      <div className="filters"><label className="filter"><Icon name="calendar" size={17}/><select aria-label="Month" value={period} onChange={e=>setPeriod(e.target.value)}><option value="all">All time</option>{months.map(m=><option key={m} value={m}>{new Date(m+'-01T12:00:00').toLocaleDateString('en-IN',{month:'long',year:'numeric'})}</option>)}</select></label><label className="filter"><select aria-label="Category" value={category} onChange={e=>setCategory(e.target.value)}><option value="all">All categories</option>{allCategories.map(c=><option key={c}>{c}</option>)}</select></label><label className="filter search"><Icon name="search" size={17}/><input aria-label="Search expenses" placeholder="Search expenses" value={search} onChange={e=>setSearch(e.target.value)}/></label><button className="secondary export" disabled={!selected.length} onClick={exportCsv}><Icon name="download" size={17}/> Export CSV</button></div>
      {loading?<div className="card empty">Loading expenses…</div>:<>
      {page!=='Transactions'&&<>
        <section className="stats"><article className="card stat featured"><div className="stat-label">Total spent <Icon name="wallet"/></div><strong>{money(total)}</strong><small>{period==='all'?'All selected dates':'Selected month'}</small></article><article className="card stat"><div className="stat-label">Transactions <Icon name="receipt"/></div><strong>{selected.length}</strong><small>Matching expenses</small></article><article className="card stat"><div className="stat-label">Average expense <Icon name="chart"/></div><strong>{money(selected.length?Math.round(total/selected.length):0)}</strong><small>Per transaction</small></article></section>
        <section className="charts">
          <article className="card chart-card"><div className="card-head"><h2>Spending by category</h2><span>{groups.length} categories</span></div>{groups.length?<div className="donut-layout"><div className="donut" style={{background:'conic-gradient('+gradient+')'}} role="img" aria-label="Spending by category"><div className="donut-hole"><small>Total</small><b>{money(total)}</b></div></div><div className="legend">{groups.map(g=><div className="legend-row" key={g.name}><span className="swatch" style={{background:colorFor(g.name)}}/><span>{g.name}</span><b>{money(g.total)}</b></div>)}</div></div>:<div className="empty"><Icon name="chart" size={30}/>Add an expense to see category totals.</div>}</article>
          <article className="card chart-card"><div className="card-head"><h2>Monthly spending</h2><span>INR</span></div>{monthly.length?<div className="bar-list">{monthly.map(m=><div key={m.name} className="bar-item"><div><span>{new Date(m.name+'-01T12:00:00').toLocaleDateString('en-IN',{month:'short',year:'numeric'})}</span><b>{money(m.total)}</b></div><div className="track"><div style={{width:100*m.total/max+'%'}}/></div></div>)}</div>:<div className="empty"><Icon name="calendar" size={30}/>No monthly spending to display yet.</div>}</article>
        </section>
      </>}
      {page!=='Reports'&&<section className="card transactions"><div className="card-head"><div><h2>{page==='Overview'?'Recent transactions':'All transactions'}</h2><span>{selected.length} matching expenses</span></div>{page==='Overview'&&<button className="link-button" onClick={()=>changePage('Transactions')}>View all <Icon name="arrow" size={16}/></button>}</div>
      {selected.length?<div className="table-wrap"><table><thead><tr><th>Description</th><th>Category</th><th>Date</th><th className="numeric">Amount</th><th>Actions</th></tr></thead><tbody>{(page==='Overview'?selected.slice(0,6):selected).map(e=><tr key={e.id}><td><div className="description"><span className="transaction-icon" style={{color:colorFor(e.category)}}><Icon name="receipt" size={18}/></span><strong>{e.title}</strong></div></td><td><span className="category-tag"><span style={{background:colorFor(e.category)}}/>{e.category}</span></td><td>{readableDate(e.date)}</td><td className="numeric amount">{money(paise(e))}</td><td><div className="actions"><button className="icon-button" aria-label={'Edit '+e.title} onClick={()=>openForm(e)}><Icon name="edit" size={17}/></button><button className="icon-button danger" aria-label={'Delete '+e.title} onClick={()=>{setDeleting(e);setDeleteError('')}}><Icon name="trash" size={17}/></button></div></td></tr>)}</tbody></table></div>:<div className="empty"><Icon name="receipt" size={32}/><strong>{items.length?'No matching expenses':'No expenses yet'}</strong><span>{items.length?'Try changing the filters.':'Record your first expense to get started.'}</span>{!items.length&&<button className="primary" onClick={()=>openForm()}><Icon name="plus" size={17}/> Add expense</button>}</div>}</section>}
      </>}
      <footer>Ledger · Your expenses, stored locally.</footer>
    </main>
    <dialog ref={dialog} onCancel={e=>{e.preventDefault();closeDialog()}}>{form&&<form onSubmit={save}><div className="dialog-head"><h2>{editing?'Edit expense':'Add expense'}</h2><button type="button" className="icon-button" onClick={closeDialog} aria-label="Close" disabled={saving}><Icon name="x"/></button></div>{formError&&<div className="alert error" role="alert">{formError}</div>}<label>Description<input required autoFocus maxLength={100} value={form.title} onChange={e=>setForm({...form,title:e.target.value})} placeholder="e.g. Lunch"/></label><label>Amount (₹)<input required type="number" min="0.01" max="100000000" step="0.01" value={form.amount} onChange={e=>setForm({...form,amount:e.target.value})} placeholder="0.00"/></label><div className="form-grid"><label>Category<select value={form.category} onChange={e=>setForm({...form,category:e.target.value})}>{allCategories.map(c=><option key={c}>{c}</option>)}</select></label><label>Date<input required type="date" value={form.date} onChange={e=>setForm({...form,date:e.target.value})}/></label></div><div className="dialog-actions"><button type="button" className="secondary" onClick={closeDialog} disabled={saving}>Cancel</button><button className="primary" disabled={saving}>{saving?'Saving…':'Save expense'}</button></div></form>}{deleting&&<div><div className="dialog-head"><h2>Delete expense?</h2><button className="icon-button" aria-label="Close" onClick={closeDialog} disabled={saving}><Icon name="x"/></button></div><p className="subtitle">Delete “{deleting.title}” ({money(paise(deleting))})? This cannot be undone.</p>{deleteError&&<div className="alert error">{deleteError}</div>}<div className="dialog-actions"><button className="secondary" onClick={closeDialog} disabled={saving}>Cancel</button><button className="delete-button" onClick={remove} disabled={saving}>{saving?'Deleting…':'Delete expense'}</button></div></div>}</dialog>
  </div>
}
createRoot(document.getElementById('root')).render(<App/>);
