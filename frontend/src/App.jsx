import { useState, useEffect } from 'react'

function App() {
  // employees holds the data; setEmployees changes it and updates the screen
  const [employees, setEmployees] = useState([])

  // Runs once, when the component first appears
  useEffect(() => {
    fetch('http://127.0.0.1:8000/employees')
      .then((response) => response.json())
      .then((data) => setEmployees(data.employees))
      .catch((error) => console.error(error))
  }, [])

  return (
    <div>
      <h1>Employee Management</h1>

      <ul>
        {employees.map((employee) => (
          <li key={employee.id}>
            {employee.name} - {employee.department} - {employee.salary}
          </li>
        ))}
      </ul>
    </div>
  )
}

export default App
