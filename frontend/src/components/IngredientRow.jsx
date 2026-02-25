export default function IngredientRow({ ingredient }) {
  const { name, quantity, unit, notes, have_enough, pantry_quantity, pantry_unit } = ingredient

  return (
    <tr>
      <td style={{ fontWeight: 500 }}>{name}</td>
      <td>{quantity} {unit}</td>
      <td>
        {pantry_quantity > 0
          ? `${pantry_quantity} ${pantry_unit || unit}`
          : <span style={{ color: '#999' }}>none</span>}
      </td>
      <td>
        <span className={have_enough ? 'badge-can-make' : 'badge-missing'}>
          {have_enough ? '✓' : '✗'}
        </span>
      </td>
      {notes && <td style={{ color: '#888', fontSize: '0.85rem' }}>{notes}</td>}
    </tr>
  )
}
