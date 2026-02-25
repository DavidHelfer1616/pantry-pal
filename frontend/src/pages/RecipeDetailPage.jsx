import { useEffect, useState } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { getRecipe, deleteRecipe } from '../api/client'
import IngredientRow from '../components/IngredientRow'

export default function RecipeDetailPage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [recipe, setRecipe] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    getRecipe(id)
      .then(setRecipe)
      .catch(e => setError(e.message))
      .finally(() => setLoading(false))
  }, [id])

  async function handleDelete() {
    if (!confirm('Delete this recipe?')) return
    await deleteRecipe(id)
    navigate('/')
  }

  if (loading) return <div className="page"><p>Loading...</p></div>
  if (error) return <div className="page"><p className="error">{error}</p></div>
  if (!recipe) return null

  const tags = recipe.tags ? recipe.tags.split(',').map(t => t.trim()).filter(Boolean) : []

  return (
    <div className="page">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 20 }}>
        <div>
          <h1 style={{ fontSize: '1.8rem', fontWeight: 700 }}>{recipe.name}</h1>
          <p style={{ color: '#666', marginTop: 4 }}>Serves {recipe.servings}</p>
          <div style={{ marginTop: 8 }}>
            {tags.map(tag => <span key={tag} className="tag">{tag}</span>)}
            <span style={{ marginLeft: 8 }} className={recipe.can_make ? 'badge-can-make' : 'badge-missing'}>
              {recipe.can_make ? '✓ Can make now' : '✗ Missing ingredients'}
            </span>
          </div>
        </div>
        <div style={{ display: 'flex', gap: 8 }}>
          <Link to={`/recipes/${id}/edit`}><button className="btn-secondary">Edit</button></Link>
          <button className="btn-danger" onClick={handleDelete}>Delete</button>
        </div>
      </div>

      {recipe.description && (
        <div className="card">
          <p>{recipe.description}</p>
        </div>
      )}

      <h2 style={{ fontWeight: 700, marginBottom: 12, fontSize: '1.1rem' }}>Ingredients</h2>
      <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
        <table>
          <thead>
            <tr>
              <th>Ingredient</th>
              <th>Needed</th>
              <th>In Pantry</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {recipe.ingredients.map(ing => (
              <IngredientRow key={ing.id} ingredient={ing} />
            ))}
          </tbody>
        </table>
      </div>

      {recipe.instructions && (
        <>
          <h2 style={{ fontWeight: 700, margin: '20px 0 12px', fontSize: '1.1rem' }}>Instructions</h2>
          <div className="card">
            <p style={{ whiteSpace: 'pre-wrap', lineHeight: 1.7 }}>{recipe.instructions}</p>
          </div>
        </>
      )}
    </div>
  )
}
