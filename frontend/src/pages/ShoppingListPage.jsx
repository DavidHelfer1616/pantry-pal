import { useEffect, useState } from 'react'
import { getRecipes, generateShoppingList } from '../api/client'

export default function ShoppingListPage() {
  const [recipes, setRecipes] = useState([])
  const [selected, setSelected] = useState(new Set())
  const [list, setList] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  useEffect(() => {
    getRecipes().then(setRecipes).catch(e => setError(e.message))
  }, [])

  function toggleRecipe(id) {
    setSelected(prev => {
      const next = new Set(prev)
      next.has(id) ? next.delete(id) : next.add(id)
      return next
    })
    setList(null)
  }

  async function handleGenerate() {
    if (selected.size === 0) return
    setLoading(true)
    setError(null)
    try {
      setList(await generateShoppingList([...selected]))
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page">
      <h1 className="page-title">Shopping List</h1>

      <div className="card">
        <p style={{ fontWeight: 600, marginBottom: 12 }}>Select recipes to shop for:</p>
        {recipes.length === 0 && <p style={{ color: '#888' }}>No recipes yet. Add some first!</p>}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          {recipes.map(r => (
            <label key={r.id} style={{ display: 'flex', alignItems: 'center', gap: 10, cursor: 'pointer' }}>
              <input
                type="checkbox"
                style={{ width: 'auto', accentColor: '#3b7a57' }}
                checked={selected.has(r.id)}
                onChange={() => toggleRecipe(r.id)}
              />
              <span style={{ fontWeight: 500 }}>{r.name}</span>
              <span className={r.can_make ? 'badge-can-make' : 'badge-missing'} style={{ fontSize: '0.75rem' }}>
                {r.can_make ? '✓ have all' : '✗ missing items'}
              </span>
            </label>
          ))}
        </div>
        <button
          className="btn-primary"
          style={{ marginTop: 16 }}
          disabled={selected.size === 0 || loading}
          onClick={handleGenerate}
        >
          {loading ? 'Generating...' : `Generate List for ${selected.size} recipe${selected.size !== 1 ? 's' : ''}`}
        </button>
      </div>

      {error && <p className="error">{error}</p>}

      {list !== null && (
        <div className="card" style={{ marginTop: 8 }}>
          <p style={{ fontWeight: 600, marginBottom: 12 }}>
            {list.length === 0
              ? '🎉 You have everything you need!'
              : `${list.length} item${list.length !== 1 ? 's' : ''} to buy:`}
          </p>
          {list.length > 0 && (
            <table>
              <thead>
                <tr><th>Item</th><th>You Have</th><th>Need</th><th>To Buy</th></tr>
              </thead>
              <tbody>
                {list.map(item => (
                  <tr key={item.name}>
                    <td style={{ fontWeight: 500 }}>{item.name}</td>
                    <td style={{ color: '#888' }}>{item.have} {item.unit}</td>
                    <td>{item.have + item.needed} {item.unit}</td>
                    <td style={{ fontWeight: 700, color: '#c0392b' }}>{item.needed} {item.unit}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}
    </div>
  )
}
