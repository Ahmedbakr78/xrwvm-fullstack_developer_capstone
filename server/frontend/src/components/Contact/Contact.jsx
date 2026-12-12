import React from "react";
import Header from "../Header/Header";
import "../assets/style.css";
import contactus from "../assets/contactus.png";

const Contact = () => {
  return (
    <div>
      <Header />
      <div className="card" style={{ width: "80%", margin: "auto", marginTop: "5%" }}>
        <div className="banner">
          <h3>Contact Us</h3>
          <p>We would love to hear from you.</p>
        </div>
        <div style={{ display: "flex", flexDirection: "row", alignItems: "center", padding: 16 }}>
          <img src={contactus} alt="contact us" style={{ width: "30%" }} />
          <div style={{ paddingLeft: 24 }}>
            <p><strong>Address:</strong> 123 Main Street, Springfield, IL 62701</p>
            <p><strong>Email:</strong> support@bestcars.com</p>
            <p><strong>Phone:</strong> +1 (555) 123-4567</p>
            <p><strong>Hours:</strong> Monday - Friday, 9:00 - 18:00</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Contact;
