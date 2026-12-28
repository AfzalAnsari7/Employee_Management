import { useState, useEffect } from 'react'
import EmployeeForm from './components/EmployeeForm'
import EmployeeList from './components/EmployeeList'

function App() {
  const [employees, setEmployees] = useState([])

  // Load the saved records once, when the page opens
  useEffect(() => {
    fetch('http://127.0.0.1:8000/employees')
      .then((response) => response.json())
      .then((data) => setEmployees(data.employees))
      .catch((error) => console.error(error))
  }, [])

  // Add the new record to the table without reloading the page
  function handleAdd(newEmployee) {
    setEmployees((current) => [...current, newEmployee])
  }

  return (
    <>
      <EmployeeForm onAdd={handleAdd} />
      <EmployeeList employees={employees} />
    </>
  )
}

export default App
