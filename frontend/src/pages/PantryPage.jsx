import { useEffect, useState } from 'react'
import { getPantry, upsertPantryItem, updatePantryItem, deletePantryItem } from '../api/client'

const UNITS = ['', 'cups', 'tbsp', 'tsp', 'oz', 'g', 'kg', 'lb', 'ml', 'L', 'pieces', 'cloves', 'slices']

const emptyForm = { name: '', quantity: '', unit: '' }

export default function PantryPage() {
  const [items, setItems] = useState([])
  const [form, setForm] = useState(emptyForm)
  const [editId, setEditId] = useState(null)
  const [editValues, setEditValues] = useState({})
  const [error, setError] = useState(null)
  const [search, setSearch] = useState('')

  useEffect(() => { load() }, [])

  async function load() {
    try {
      setItems(await getPantry())
    } catch (e) {
      setError(e.message)
    }
  }

  async function handleAdd(e) {
    e.preventDefault()
    if (!form.name.trim()) return
    try {
      await upsertPantryItem({ name: form.name.trim(), quantity: Number(form.quantity) || 0, unit: form.unit })
      setForm(emptyForm)
      load()
    } catch (e) {
      setError(e.message)
    }
  }

  function startEdit(item) {
    setEditId(item.id)
    setEditValues({ quantity: item.quantity, unit: item.unit })
  }

  async function saveEdit(item) {
    try {
      await updatePantryItem(item.id, { quantity: Number(editValues.quantity), unit: editValues.unit })
      setEditId(null)
      load()
    } catch (e) {
      setError(e.message)
    }
  }

  async function handleDelete(id) {
    if (!confirm('Remove this item from your pantry?')) return
    await deletePantryItem(id)
    load()
  }

  const filtered = items.filter(i => i.name.toLowerCase().includes(search.toLowerCase()))

  return (
    <div className="page">
      <h1 className="page-title">Pantry</h1>

      <form onSubmit={handleAdd} className="card">
        <p style={{ fontWeight: 600, marginBottom: 12 }}>Add / Update Item</p>
        <div className="form-row">
          <input placeholder="Ingredient name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} />
          <input type="number" placeholder="Quantity" min="0" step="any" value={form.quantity} onChange={e => setForm(f => ({ ...f, quantity: e.target.value }))} />
          <select value={form.unit} onChange={e => setForm(f => ({ ...f, unit: e.target.value }))}>
            {UNITS.map(u => <option key={u} value={u}>{u || '— unit —'}</option>)}
          </select>
          <button type="submit" className="btn-primary">Add</button>
        </div>
      </form>

      {error && <p className="error">{error}</p>}

      <div className="form-group" style={{ marginBottom: 12 }}>
        <input placeholder="Search pantry..." value={search} onChange={e => setSearch(e.target.value)} />
      </div>

      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <table>
          <thead>
            <tr><th>Item</th><th>Quantity</th><th>Unit</th><th></th></tr>
          </thead>
          <tbody>
            {filtered.length === 0 && (
              <tr><td colSpan={4} style={{ color: '#888', textAlign: 'center', padding: 20 }}>No items found.</td></tr>
            )}
            {filtered.map(item => (
              <tr key={item.id}>
                <td style={{ fontWeight: 500 }}>{item.name}</td>
                <td>
                  {editId === item.id
                    ? <input type="number" style={{ width: 80 }} value={editValues.quantity} onChange={e => setEditValues(v => ({ ...v, quantity: e.target.value }))} />
                    : item.quantity}
                </td>
                <td>
                  {editId === item.id
                    ? <select style={{ width: 100 }} value={editValues.unit} onChange={e => setEditValues(v => ({ ...v, unit: e.target.value }))}>
                        {UNITS.map(u => <option key={u} value={u}>{u || '—'}</option>)}
                      </select>
                    : item.unit || '—'}
                </td>
                <td style={{ display: 'flex', gap: 6 }}>
                  {editId === item.id
                    ? <>
                        <button className="btn-primary" style={{ padding: '4px 10px' }} onClick={() => saveEdit(item)}>Save</button>
                        <button className="btn-secondary" style={{ padding: '4px 10px' }} onClick={() => setEditId(null)}>Cancel</button>
                      </>
                    : <>
                        <button className="btn-secondary" style={{ padding: '4px 10px' }} onClick={() => startEdit(item)}>Edit</button>
                        <button className="btn-danger" style={{ padding: '4px 10px' }} onClick={() => handleDelete(item.id)}>✕</button>
                      </>}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
