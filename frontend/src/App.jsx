import { useEffect, useState } from "react";
import api from "./api";
import "bootstrap/dist/css/bootstrap.min.css";

function App() {
  // Dashboard state
  const [dashboard, setDashboard] = useState({});
  const [loans, setLoans] = useState([]);

  // Form state
  const [borrowerName, setBorrowerName] = useState("");
  const [loanAmount, setLoanAmount] = useState("");
  const [emi, setEmi] = useState("");
  const [duration, setDuration] = useState("");
  const [monthlyIncome, setMonthlyIncome] = useState("");

  // Load dashboard on page load
  useEffect(() => {
    loadDashboard();
    loadLoans();
  }, []);

  // Dashboard API
  const loadDashboard = async () => {
    try {
      const res = await api.get("/dashboard");

      console.log("Dashboard Data:", res.data);

      setDashboard(res.data);

    } catch (err) {
      console.error("Dashboard Error:", err);
    }
  };
  const loadLoans = async () => {
    try {
      const res = await api.get("/loans");

      console.log("Loans Data:", res.data);

      setLoans(res.data);

    } catch (err) {
      console.error("Loan Error:", err);
    }
  };

  // Add Loan API
  const addLoan = async () => {
    try {
      await api.post("/loan", {
        borrower_name: borrowerName,
        loan_amount: Number(loanAmount),
        emi: Number(emi),
        duration: Number(duration),
        monthly_income: Number(monthlyIncome),
      });

      alert("Loan added successfully!");

      setBorrowerName("");
      setLoanAmount("");
      setEmi("");
      setDuration("");
      setMonthlyIncome("");

      loadDashboard();
      loadLoans(); // Refresh table
    } catch (err) {
      console.error(err);
      alert("Failed to add loan.");
    }
  };
  const deleteLoan = async (id) => {
    try {
      await api.delete(`/loan/${id}`);
      alert("Loan deleted successfully!");
      loadDashboard();
      loadLoans();
    } catch (err) {
      console.error(err);
      alert("Failed to delete loan.");
    }
  };

  const aiRecommendation = async (id) => {
    try {
      const res = await api.get(`/ai/recommendation/${id}`);
      alert(res.data.recommendation || JSON.stringify(res.data));
    } catch (err) {
      console.error(err);
      alert("Failed to get AI recommendation.");
    }
  };

  const aiAnalysis = async (id) => {
    try {
      const res = await api.get(`/ai/analysis/${id}`);
      alert(res.data.analysis || JSON.stringify(res.data));
    } catch (err) {
      console.error(err);
      alert("Failed to get AI analysis.");
    }
  };

  const aiLetter = async (id) => {
    try {
      const res = await api.get(`/ai/letter/${id}`);
      alert(res.data.letter || JSON.stringify(res.data));
    } catch (err) {
      console.error(err);
      alert("Failed to generate AI letter.");
    }
  };


  return (
    <div className="container mt-5">

      <h1 className="mb-4">
        AI Debt Relief & Financial Recovery Platform
      </h1>

      {/* Dashboard Cards */}
      <div className="row g-3">

        <div className="col-md-3">
          <div className="card shadow p-3 text-center">
            <h5>Total Loans</h5>
            <h2>{dashboard.total_loans}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow p-3 text-center">
            <h5>Total Amount</h5>
            <h2>₹ {dashboard.total_loan_amount}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow p-3 text-center">
            <h5>Average EMI</h5>
            <h2>₹ {dashboard.average_emi}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow p-3 text-center">
            <h5>Average Income</h5>
            <h2>₹ {dashboard.average_monthly_income}</h2>
          </div>
        </div>

      </div>

      <hr className="my-5" />

      {/* Add Loan Form */}
      <h2 className="mb-3">Add New Loan</h2>

      <div className="row">

        <div className="col-md-4 mb-3">
          <input
            className="form-control"
            placeholder="Borrower Name"
            value={borrowerName}
            onChange={(e) => setBorrowerName(e.target.value)}
          />
        </div>

        <div className="col-md-4 mb-3">
          <input
            type="number"
            className="form-control"
            placeholder="Loan Amount"
            value={loanAmount}
            onChange={(e) => setLoanAmount(e.target.value)}
          />
        </div>

        <div className="col-md-4 mb-3">
          <input
            type="number"
            className="form-control"
            placeholder="EMI"
            value={emi}
            onChange={(e) => setEmi(e.target.value)}
          />
        </div>

        <div className="col-md-4 mb-3">
          <input
            type="number"
            className="form-control"
            placeholder="Duration (Months)"
            value={duration}
            onChange={(e) => setDuration(e.target.value)}
          />
        </div>

        <div className="col-md-4 mb-3">
          <input
            type="number"
            className="form-control"
            placeholder="Monthly Income"
            value={monthlyIncome}
            onChange={(e) => setMonthlyIncome(e.target.value)}
          />
        </div>

      </div>

      <button
        className="btn btn-primary"
        onClick={addLoan}
      >
        Add Loan
      </button>
      <hr className="my-5" />

      <h2>Loan Records</h2>

      <table className="table table-bordered table-striped mt-3">
        <thead className="table-dark">
          <tr>
            <th>ID</th>
            <th>Borrower</th>
            <th>Loan Amount</th>
            <th>EMI</th>
            <th>Duration</th>
            <th>Monthly Income</th>
            <th>Recommendation</th>
            <th>Analysis</th>
            <th>Letter</th>
            <th>Delete</th>
          </tr>
        </thead>

        <tbody>
          {loans.map((loan) => (
            <tr key={loan.id}>
              <td>{loan.id}</td>
              <td>{loan.borrower_name}</td>
              <td>₹ {loan.loan_amount}</td>
              <td>₹ {loan.emi}</td>
              <td>{loan.duration}</td>
              <td>₹ {loan.monthly_income}</td>

              <td>
                <button
                  className="btn btn-success btn-sm"
                  onClick={() => aiRecommendation(loan.id)}
                >
                  AI
                </button>
              </td>

              <td>
                <button
                  className="btn btn-info btn-sm"
                  onClick={() => aiAnalysis(loan.id)}
                >
                  Analysis
                </button>
              </td>

              <td>
                <button
                  className="btn btn-warning btn-sm"
                  onClick={() => aiLetter(loan.id)}
                >
                  Letter
                </button>
              </td>

              <td>
                <button
                  className="btn btn-danger btn-sm"
                  onClick={() => deleteLoan(loan.id)}
                >
                  Delete
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;