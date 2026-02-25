const BASE = ''  // proxied through Vite to http://localhost:8000

async function request(method, path, body) {
  const res = await fetch(`${BASE}${path}`, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || 'Request failed')
  }
  if (res.status === 204) return null
  return res.json()
}

// Recipes
export const getRecipes = () => request('GET', '/recipes/')
export const getRecipe = (id) => request('GET', `/recipes/${id}`)
export const createRecipe = (data) => request('POST', '/recipes/', data)
export const updateRecipe = (id, data) => request('PUT', `/recipes/${id}`, data)
export const deleteRecipe = (id) => request('DELETE', `/recipes/${id}`)

// Pantry
export const getPantry = () => request('GET', '/pantry/')
export const upsertPantryItem = (data) => request('POST', '/pantry/', data)
export const updatePantryItem = (id, data) => request('PUT', `/pantry/${id}`, data)
export const deletePantryItem = (id) => request('DELETE', `/pantry/${id}`)

// Shopping list
export const generateShoppingList = (recipeIds) =>
  request('POST', '/shopping-list/', { recipe_ids: recipeIds })
