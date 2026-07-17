import './App.css'
import BookingMenuPage from './pages/BookingMenuPage'
import HomePage from './pages/HomePage'
import { Routes, Route } from 'react-router'
const App = () => {
  return (
    <div className='h-screen w-screen flex flex-col items-center lg:pt-[5rem]'>
      <Routes>
        <Route path='/' element={<HomePage/>}/>
        <Route path='/menu' element={<BookingMenuPage/>}/>
      </Routes>
    </div>
  )
}

export default App