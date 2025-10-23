import { API_BASE_URL } from "../constants/Config";

export async function fetchExpenses() {
  const res = await fetch(`${API_BASE_URL}/api/v1/expenses/all-pending`);
  const data = await res.json();
  return data;
}
