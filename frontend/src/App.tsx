import './App.css'
import BookingMenuPage from './pages/BookingMenuPage'
import HomePage from './pages/HomePage'
import { Routes, Route } from 'react-router'
import MastersPage from './pages/MastersPage'
const App = () => {
  return (
    <div className='h-screen w-screen flex flex-col items-center lg:pt-[5rem]'>
      <Routes>
        <Route path='/' element={<HomePage/>}/>
        <Route path='/menu' element={<BookingMenuPage/>}/>
        <Route path='/menu/master' element={<MastersPage/>}></Route>
      </Routes>
    </div>
  )
}

export default App