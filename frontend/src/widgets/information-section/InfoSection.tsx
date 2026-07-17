import React from 'react'

const InfoSection = () => {
  return (
    <div className='w-screen h-1/3 bg-gray rounded-md drop-shadow-md flex items-center flex-col justify-center lg:w-1/4 h-1/3'>
        <img src="/pointer.svg" alt="Pointer.svg" className='size-35'/>
        <p className='font-axiforma font-black text-3xl text-textblack'>ЗДЕСЬ СТРИГУТ</p>
        <p className='font-helveticalight text-textgray text-l'>Парикмахерские услуги</p>
        <p className='font-helveticalight text-textgray text-l'>улица Островского, 20</p>
      </div>
  )
}

export default InfoSection