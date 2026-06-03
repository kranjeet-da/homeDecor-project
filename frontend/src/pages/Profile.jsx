import React, { useEffect, useState } from "react";
import { fetchUserProfile } from "../services/api";

function Profile() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadProfile = async () => {
      try {
        const userData = await fetchUserProfile();



        console.log("USER DATA:", userData);

        setUser(userData);
      } catch (error) {
        console.error(
          "Error fetching user profile:",
          error
        );
      } finally {
        setLoading(false);
      }
    };

    loadProfile();
  }, []);

  if (loading) {
    return <h2>Loading...</h2>;
  }

  if (!user) {
    return <h2>User not found</h2>;
  }
  if (user.detail === "Invalid token") {
    return (
        <div className="profile-container">
          <h2>Profile</h2>
          <p>Invalid token</p>
        </div>
    );
  }

  return (
    <div className="profile-container">
      <h1>Profile</h1>

      <div>
        <strong>ID:</strong> {user.id}
      </div>

      <div>
        <strong>Username:</strong> {user.username}
      </div>

      <div>
        <strong>Email:</strong> {user.email}
      </div>

      <div>
        <strong>Role:</strong> {user.role}
      </div>
    </div>
  );
}

export default Profile;