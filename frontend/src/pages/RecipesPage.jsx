import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { getRecipes } from '../api/client'
import RecipeCard from '../components/RecipeCard'

export default function RecipesPage() {
  const [recipes, setRecipes] = useState([])
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    getRecipes()
      .then(setRecipes)
      .catch(e => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  const filtered = recipes.filter(r =>
    r.name.toLowerCase().includes(search.toLowerCase()) ||
    (r.tags || '').toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div className="page">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
        <h1 className="page-title" style={{ margin: 0 }}>Recipes</h1>
        <Link to="/recipes/new"><button className="btn-primary">+ New Recipe</button></Link>
      </div>

      <div className="form-group">
        <input
          placeholder="Search by name or tag..."
          value={search}
          onChange={e => setSearch(e.target.value)}
        />
      </div>

      {loading && <p>Loading...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && filtered.length === 0 && <p style={{ color: '#888' }}>No recipes found.</p>}
      {filtered.map(recipe => <RecipeCard key={recipe.id} recipe={recipe} />)}
    </div>
  )
}
