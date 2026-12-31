import { useState } from 'react'
import Tabecreate from './Components/Tabecreate'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
// import './App.css'
import './johanasamehmojar.css'

function AppJohana() {
  const [count, setCount] = useState(0)


  return (
    <>
      <section id="center">
        <div className="hero">
          <img src={heroImg} className="base" width="170" height="179" alt="" />
          <img src={reactLogo} className="framework" alt="React logo" />
          <img src={viteLogo} className="vite" alt="Vite logo" />
        </div>
        <div>
          <h1>Johana's Frontend started</h1>
          <p>Welcome!</p>
          <p>Happy New Year 2027!</p>
        </div>
        <div><Tabecreate /></div>
        
        <button
          type="button"
          className="counter"
          onClick={() => setCount((count) => count + 1)}
        >
          Count is {count}
        </button>
      </section>

      <div className="ticks"></div>

      <div className="ticks"></div>
      <section id="spacer"></section>
    </>
  )
}

export default AppJohana
