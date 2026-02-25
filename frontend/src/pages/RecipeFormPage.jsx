import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { getRecipe, createRecipe, updateRecipe } from '../api/client'

const UNITS = ['', 'cups', 'tbsp', 'tsp', 'oz', 'g', 'kg', 'lb', 'ml', 'L', 'pieces', 'cloves', 'slices']

const emptyIngredient = () => ({ name: '', quantity: '', unit: '', notes: '' })

export default function RecipeFormPage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const isEdit = Boolean(id)

  const [form, setForm] = useState({
    name: '', description: '', instructions: '', servings: 1, tags: '',
  })
  const [ingredients, setIngredients] = useState([emptyIngredient()])
  const [error, setError] = useState(null)
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    if (!isEdit) return
    getRecipe(id).then(r => {
      setForm({ name: r.name, description: r.description, instructions: r.instructions, servings: r.servings, tags: r.tags })
      setIngredients(r.ingredients.length ? r.ingredients.map(i => ({ name: i.name, quantity: i.quantity, unit: i.unit, notes: i.notes })) : [emptyIngredient()])
    })
  }, [id, isEdit])

  function setField(field, value) {
    setForm(f => ({ ...f, [field]: value }))
  }

  function setIng(index, field, value) {
    setIngredients(prev => prev.map((ing, i) => i === index ? { ...ing, [field]: value } : ing))
  }

  function addIngredient() {
    setIngredients(prev => [...prev, emptyIngredient()])
  }

  function removeIngredient(index) {
    setIngredients(prev => prev.filter((_, i) => i !== index))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setError(null)
    setSaving(true)
    try {
      const payload = {
        ...form,
        servings: Number(form.servings),
        ingredients: ingredients
          .filter(i => i.name.trim())
          .map(i => ({ ...i, quantity: Number(i.quantity) || 0 })),
      }
      const result = isEdit
        ? await updateRecipe(id, payload)
        : await createRecipe(payload)
      navigate(`/recipes/${result.id}`)
    } catch (e) {
      setError(e.message)
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="page">
      <h1 className="page-title">{isEdit ? 'Edit Recipe' : 'New Recipe'}</h1>
      <form onSubmit={handleSubmit}>
        <div className="card">
          <div className="form-group">
            <label>Recipe Name *</label>
            <input required value={form.name} onChange={e => setField('name', e.target.value)} placeholder="e.g. Spaghetti Bolognese" />
          </div>
          <div className="form-row">
            <div className="form-group">
              <label>Servings</label>
              <input type="number" min="1" value={form.servings} onChange={e => setField('servings', e.target.value)} />
            </div>
            <div className="form-group">
              <label>Tags (comma-separated)</label>
              <input value={form.tags} onChange={e => setField('tags', e.target.value)} placeholder="e.g. dinner, pasta, italian" />
            </div>
          </div>
          <div className="form-group">
            <label>Description</label>
            <textarea rows={2} value={form.description} onChange={e => setField('description', e.target.value)} placeholder="Brief description..." />
          </div>
        </div>

        <h2 style={{ fontWeight: 700, margin: '16px 0 10px', fontSize: '1.05rem' }}>Ingredients</h2>
        <div className="card">
          {ingredients.map((ing, i) => (
            <div key={i} className="form-row" style={{ alignItems: 'flex-end', marginBottom: 10 }}>
              <div style={{ flex: 2 }} className="form-group" style={{ margin: 0 }}>
                <input placeholder="Ingredient name" value={ing.name} onChange={e => setIng(i, 'name', e.target.value)} />
              </div>
              <div style={{ flex: 1 }}>
                <input type="number" placeholder="Qty" min="0" step="any" value={ing.quantity} onChange={e => setIng(i, 'quantity', e.target.value)} />
              </div>
              <div style={{ flex: 1 }}>
                <select value={ing.unit} onChange={e => setIng(i, 'unit', e.target.value)}>
                  {UNITS.map(u => <option key={u} value={u}>{u || '—'}</option>)}
                </select>
              </div>
              <div style={{ flex: 1.5 }}>
                <input placeholder="Notes (optional)" value={ing.notes} onChange={e => setIng(i, 'notes', e.target.value)} />
              </div>
              <button type="button" className="btn-danger" style={{ padding: '8px 12px' }} onClick={() => removeIngredient(i)}>✕</button>
            </div>
          ))}
          <button type="button" className="btn-secondary" onClick={addIngredient} style={{ marginTop: 4 }}>+ Add Ingredient</button>
        </div>

        <h2 style={{ fontWeight: 700, margin: '16px 0 10px', fontSize: '1.05rem' }}>Instructions</h2>
        <div className="card">
          <textarea rows={8} value={form.instructions} onChange={e => setField('instructions', e.target.value)} placeholder="Step-by-step instructions..." />
        </div>

        {error && <p className="error">{error}</p>}

        <div style={{ display: 'flex', gap: 8, marginTop: 20 }}>
          <button type="submit" className="btn-primary" disabled={saving}>{saving ? 'Saving...' : 'Save Recipe'}</button>
          <button type="button" className="btn-secondary" onClick={() => navigate(-1)}>Cancel</button>
        </div>
      </form>
    </div>
  )
}
