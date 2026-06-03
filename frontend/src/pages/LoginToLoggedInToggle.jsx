import React, { useState } from "react";
import Login from "./Login";
import LoggedIn from "./LoggedIn";

function AuthContainer() {
  const [isLoggedIn, setIsLoggedIn] = useState(
    !!localStorage.getItem("access_token")
  );

  const handleLogin = () => {
    setIsLoggedIn(true);
  };

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    setIsLoggedIn(false);
  };

  return (
    <>
      {isLoggedIn ? (
        <LoggedIn
          onLogout={handleLogout}
        />
      ) : (
        <Login
          onLogin={handleLogin}
        />
      )}
    </>
  );
}

export default AuthContainer;