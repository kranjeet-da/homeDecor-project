import React from "react";

function LoggedIn({ onLogout }) {
  return (
    <div>
      <h3>Logged In</h3>

      <button onClick={onLogout}>
        Logout
      </button>
    </div>
  );
}

export default LoggedIn;