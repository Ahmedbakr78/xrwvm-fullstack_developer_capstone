import React from "react";
import Header from "../Header/Header";
import "../assets/style.css";
import person from "../assets/person.png";

const team = [
  {
    name: "Ahmed Bakr",
    title: "Full Stack Application Developer",
    text: "Builds the Django services, the React front end and the cloud deployment for Best Cars.",
    email: "ahmed@example.com",
  },
  {
    name: "Sara Ali",
    title: "Frontend Engineer",
    text: "Designs and implements the dealer and review pages with React and Bootstrap.",
    email: "sara@example.com",
  },
  {
    name: "Omar Hassan",
    title: "Backend Engineer",
    text: "Maintains the dealership and review APIs and the sentiment analysis microservice.",
    email: "omar@example.com",
  },
];

const About = () => {
  return (
    <div>
      <Header />
      <div className="card" style={{ width: "80%", margin: "auto", marginTop: "5%" }}>
        <div className="banner">
          <h3>About Us</h3>
          <p>
            Best Cars is a nationwide network of car dealerships. We connect buyers with
            trusted dealers and honest reviews.
          </p>
        </div>
        <div style={{ display: "flex", flexDirection: "row", margin: "auto", padding: 12 }}>
          {team.map((member) => (
            <div className="card" style={{ width: "30%" }} key={member.name}>
              <img className="card-img-top" src={person} alt="team member" />
              <div className="card-body">
                <p className="title">{member.name}</p>
                <p>{member.title}</p>
                <p className="card-text">{member.text}</p>
                <p>{member.email}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default About;
