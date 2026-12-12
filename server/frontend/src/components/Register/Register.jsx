import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import "./Register.css";
import Header from "../Header/Header";

const Register = () => {
  const navigate = useNavigate();
  const [userName, setUserName] = useState("");
  const [password, setPassword] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");

  const register_url = window.location.origin + "/djangoapp/register";

  const register = async (e) => {
    e.preventDefault();
    if (!userName || !password) {
      alert("Username and password are required");
      return;
    }
    const res = await fetch(register_url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        userName,
        password,
        firstName,
        lastName,
        email,
      }),
    });
    const json = await res.json();
    if (json.error) {
      alert(json.error);
      return;
    }
    if (json.userName) {
      sessionStorage.setItem("username", json.userName);
      sessionStorage.setItem("firstname", firstName);
      sessionStorage.setItem("lastname", lastName);
      navigate("/");
      window.location.reload();
    } else {
      alert("The user could not be registered.");
    }
  };

  return (
    <div>
      <Header />
      <form className="login_panel" style={{ display: "flex", flexDirection: "column" }} onSubmit={register}>
        <h3 style={{ alignSelf: "center" }}>Sign Up</h3>
        <div>
          <span className="input_field">Username </span>
          <input type="text" className="input_field" placeholder="Username" onChange={(e) => setUserName(e.target.value)} />
        </div>
        <div>
          <span className="input_field">First name </span>
          <input type="text" className="input_field" placeholder="First name" onChange={(e) => setFirstName(e.target.value)} />
        </div>
        <div>
          <span className="input_field">Last name </span>
          <input type="text" className="input_field" placeholder="Last name" onChange={(e) => setLastName(e.target.value)} />
        </div>
        <div>
          <span className="input_field">Email </span>
          <input type="email" className="input_field" placeholder="Email" onChange={(e) => setEmail(e.target.value)} />
        </div>
        <div>
          <span className="input_field">Password </span>
          <input type="password" className="input_field" placeholder="Password" onChange={(e) => setPassword(e.target.value)} />
        </div>
        <div>
          <input className="action_button" type="submit" value="Register" />
        </div>
      </form>
    </div>
  );
};

export default Register;
