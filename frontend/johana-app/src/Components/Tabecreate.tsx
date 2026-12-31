
  import { Component } from 'react'
  import '../johanasamehmojar.css'

  const users = [
    { id: 1, name: 'Johana', role: 'Developer', status: 'Active' },
    { id: 2, name: 'Sameh', role: 'Designer', status: 'Offline' },
    { id: 3, name: 'Daddy', role: 'Manager', status: 'Active' },
    { id: 3, name: 'Mommy', role: 'Supporter', status: 'Angry' },

  ]

  export default class Tabecreate extends Component {
    render() {
    return (
      <div style={{ padding: '20px', width: '100%', maxWidth: '640px' }}>
          <h2>Team Members</h2>
          <table
            border={1}
            cellPadding={10}
            style={{ borderCollapse: 'collapse', width: '100%' }}
          >
            <thead>
              <tr style={{ backgroundColor: '#f2f2f2', textAlign: 'left' }}>
                <th>ID</th>
                <th>Name</th>
                <th>Role</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {users.map((user) => (
                <tr key={user.id}>
                  <td>{user.id}</td>
                  <td>{user.name}</td>
                  <td>{user.role}</td>
                  <td>{user.status}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )
    }
}