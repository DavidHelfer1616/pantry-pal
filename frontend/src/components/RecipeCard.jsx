import { Link } from 'react-router-dom'

export default function RecipeCard({ recipe }) {
  const tags = recipe.tags ? recipe.tags.split(',').map(t => t.trim()).filter(Boolean) : []

  return (
    <div className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
      <div>
        <Link to={`/recipes/${recipe.id}`} style={{ fontWeight: 700, fontSize: '1.05rem', color: '#1a1a1a' }}>
          {recipe.name}
        </Link>
        {recipe.description && (
          <p style={{ color: '#666', fontSize: '0.9rem', marginTop: 4 }}>{recipe.description}</p>
        )}
        <div style={{ marginTop: 8 }}>
          {tags.map(tag => <span key={tag} className="tag">{tag}</span>)}
        </div>
      </div>
      <div style={{ flexShrink: 0, marginLeft: 16 }}>
        <span className={recipe.can_make ? 'badge-can-make' : 'badge-missing'}>
          {recipe.can_make ? '✓ Can make' : '✗ Missing items'}
        </span>
      </div>
    </div>
  )
}
