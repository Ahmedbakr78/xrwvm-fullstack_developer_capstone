import React from "react";
import Header from "../Header/Header";
import "../assets/style.css";
import car_dealership from "../assets/car_dealership.jpg";

const Home = () => {
  return (
    <div>
      <Header />
      <div style={{ display: "flex", flexDirection: "column" }}>
        <div className="card" style={{ width: "50%", marginTop: 50, alignSelf: "center" }}>
          <img src={car_dealership} className="card-img-top" alt="car dealership" />
          <div className="banner">
            <h5>Welcome to our Dealerships!</h5>
            <a href="/dealers" className="btn" style={{ backgroundColor: "aqua", margin: 10 }}>
              View Dealerships
            </a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;
