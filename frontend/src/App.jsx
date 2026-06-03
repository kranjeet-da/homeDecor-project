import React from 'react';
import {Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Footer from './components/Footer';
import Home from './pages/Home';
import IdeaDetail from './pages/IdeaDetail';
import './styles/app.css';
import About from './pages/About';
import Contact from './pages/Contact';
import Cart from './pages/Cart';
import KitchenIdeaDetails from './pages/KitchenIdeaDetails';
import Signup from './pages/Singup';
import Login from './pages/Login';
import ProtectedRoute from './context/ProtectedRoute';
import Profile from './pages/Profile';
import Navbar from './components/Navbar';


const App = () => {
  return (
  
    
    <>
      {/* <Navbar /> */}
      <Header />
      <Routes>  
        <Route path="/" element={<Home />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route path="/profile" element={<ProtectedRoute><Profile /></ProtectedRoute>} />
        <Route path="/about" element={<About />} />
        <Route path="/contact" element={<Contact />} />
        <Route path="/cart" element={<Cart />} />
        <Route path="/idea/:name/items" element={<KitchenIdeaDetails />} />
        <Route path="/idea/:id" element={<IdeaDetail />} />
      </Routes>
      <Footer />
    </>
  );
};

export default App;