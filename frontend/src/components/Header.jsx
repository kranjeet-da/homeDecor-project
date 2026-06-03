import React from 'react';
import { Link } from 'react-router-dom';
import './Header.css';
// Fix the import path: place sweethomedecor.png in src/assets/
import logo from '../assets/sweethomedecor.png'; 
import { useAuth } from '../context/AuthContext';



// const Header = () => {
//     return (
//         <div className="header">
//             <div className="logo-container">
//                 <a href="/" className="logo">
//                     <img src={logo} alt="Decor Ideas Logo" className="logo" />
//                 </a>
                
//             </div>
//             <nav className='nav-items'>
//                 <ul>
//                     <li><Link to="/">Home</Link></li>
//                     <li><Link to="/about">About Us</Link></li>
//                     <li><Link to="/contact">Contact Us</Link></li>
//                     <li><Link to="/cart">Cart</Link></li>
//                 </ul>
//             </nav>
//             <div className='decor-categories'>
//                 <ul>
//                     {/* These should NOT be <Link> or <a> unless you implement category routing */}
//                     <li><Link to="/idea/Kitchen/items">Kitchen</Link></li>
//                     <li><Link to="/idea/Living Room/items">Living Room</Link></li>
//                     <li><Link to="/idea/Bedroom/items">Bedroom</Link></li>
//                     <li><Link to="/idea/Bathroom/items">Bathroom</Link></li>
//                 </ul>
//             </div>
//         </div>
//     );
// };

// export default Header;


const Header = () => {
    const { isAuthenticated, logout } = useAuth();

    return (

        <div className="header">

            {/* TOP SECTION */}
            <div className="header-top">

                {/* LOGO */}
                <div className="logo-container">
                    <Link to="/">
                        <img
                            src={logo}
                            alt="Decor Logo"
                            className="logo-image"
                        />
                    </Link>
                </div>

                {/* TOP RIGHT NAV */}
                <nav className="nav-items">

                    <ul>
                        <li><Link to="/">Home</Link></li>

                        <li>
                            <Link to="/about">
                                About Us
                            </Link>
                        </li>

                        <li>
                            <Link to="/contact">
                                Contact Us
                            </Link>
                        </li>

                        <li>
                            <Link to="/cart">
                                Cart
                            </Link>
                        </li>
                        {isAuthenticated ? (
                            <>
                                <li>
                                    <Link to="/profile">
                                        Profile
                                    </Link>
                                </li>

                                <li>
                                    <button
                                        onClick={logout}
                                        style={{
                                            background: "none",
                                            border: "none",
                                            cursor: "pointer",
                                            fontSize: "inherit"
                                        }}
                                    >
                                        Logout
                                    </button>
                                </li>
                            </>
                        ) : (
                            <>
                                <li>
                                    <Link to="/login">
                                        Login
                                    </Link>
                                </li>

                                <li>
                                    <Link to="/signup">
                                        Sign Up
                                    </Link>
                                </li>
                            </>
                        )}
                    </ul>

                </nav>

            </div>

            {/* CATEGORY ROW */}
            <div className="decor-categories">

                <ul>

                    <li>
                        <Link to="/idea/Kitchen/items">
                            Kitchen
                        </Link>
                    </li>

                    <li>
                        <Link to="/idea/Living%20Room/items">
                            Living Room
                        </Link>
                    </li>

                    <li>
                        <Link to="/idea/Bedroom/items">
                            Bedroom
                        </Link>
                    </li>

                    <li>
                        <Link to="/idea/Bathroom/items">
                            Bathroom
                        </Link>
                    </li>

                </ul>

            </div>

        </div>
    );
};

export default Header;