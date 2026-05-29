import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Footer from './components/Footer';
import Home from './pages/Home';
import IdeaDetail from './pages/IdeaDetail';
import './styles/app.css';
import About from './pages/About';
import Contact from './pages/Contact';
import Cart from './pages/Cart';
import KitchenIdeaDetails from './pages/KitchenIdeaDetails';
const App = () => {
  return (
    <Router>
      <Header />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/contact" element={<Contact />} />
        <Route path="/cart" element={<Cart />} />
        <Route path="/idea/:name/items" element={<KitchenIdeaDetails />} />
        <Route path="/idea/:id" element={<IdeaDetail />} />
        
      </Routes>
      <Footer />
    </Router>
  );
};

export default App;