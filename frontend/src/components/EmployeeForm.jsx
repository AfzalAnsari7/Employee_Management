import { useState } from 'react'

const emptyForm = { name: '', email: '', department: '', salary: '' }

function EmployeeForm({ onAdd }) {
  const [form, setForm] = useState(emptyForm)

  // Runs on every keystroke
  function handleChange(event) {
    setForm({ ...form, [event.target.name]: event.target.value })
  }

  // Runs when you click "Add"
  async function handleSubmit(event) {
    event.preventDefault() // stops the page reloading

    const response = await fetch('http://127.0.0.1:8000/employees', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...form, salary: Number(form.salary) }),
    })

    if (!response.ok) {
      alert('Could not add employee')
      return
    }

    const data = await response.json()
    onAdd(data.employee) // send the new employee to App
    setForm(emptyForm) // clear the inputs
  }

  return (
    <form onSubmit={handleSubmit}>
      <input name="name" placeholder="Name" value={form.name} onChange={handleChange} required />
      <input name="email" type="email" placeholder="Email" value={form.email} onChange={handleChange} required />
      <input name="department" placeholder="Department" value={form.department} onChange={handleChange} required />
      <input name="salary" type="number" placeholder="Salary" value={form.salary} onChange={handleChange} required />
      <button type="submit">Add</button>
    </form>
  )
}

export default EmployeeForm