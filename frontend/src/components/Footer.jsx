import React from 'react';

const Footer = () => {
    return (
        <footer>
            <div className="footer-content">
                <p>&copy; {new Date().getFullYear()} Decor Ideas. All rights reserved.</p>
                <p>Follow us on social media for more interior design inspiration!</p>
            </div>
        </footer>
    );
};

export default Footer;