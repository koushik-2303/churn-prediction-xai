import numpy as np
import pandas as pd
from pathlib import Path


def generate_synthetic_churn_data(n_samples: int = 5000, random_state: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(random_state)

    # Basic demographics
    age = rng.integers(18, 80, size=n_samples)
    is_senior_citizen = (age >= 60).astype(int)

    # Tenure in months
    tenure_months = rng.integers(1, 72, size=n_samples)

    # Contract type
    contract_types = np.array(["Month-to-month", "One year", "Two year"])
    contract_type = rng.choice(contract_types, size=n_samples, p=[0.6, 0.25, 0.15])

    # Services
    has_phone_service = rng.integers(0, 2, size=n_samples)
    has_internet_service = rng.integers(0, 2, size=n_samples)
    has_streaming = (has_internet_service & (rng.random(size=n_samples) < 0.6)).astype(int)
    has_tech_support = (has_internet_service & (rng.random(size=n_samples) < 0.5)).astype(int)

    # Monthly charges
    base_charge = 20
    phone_charge = has_phone_service * 10
    internet_charge = has_internet_service * rng.integers(20, 50, size=n_samples)
    streaming_charge = has_streaming * 8
    tech_support_charge = has_tech_support * 7

    monthly_charges = (
        base_charge
        + phone_charge
        + internet_charge
        + streaming_charge
        + tech_support_charge
        + rng.normal(0, 5, size=n_samples)
    ).clip(min=15)

    total_charges = monthly_charges * tenure_months + rng.normal(0, 100, size=n_samples)

    # Engagement / behaviour
    num_support_tickets = rng.poisson(lam=1.5, size=n_samples)
    num_logins_last_month = rng.integers(0, 50, size=n_samples)
    has_autopay = rng.integers(0, 2, size=n_samples)

    # Construct churn probability (logit-style)
    churn_score = (
        0.8 * (contract_type == "Month-to-month").astype(int)
        - 0.5 * (contract_type == "Two year").astype(int)
        + 0.4 * is_senior_citizen
        + 0.6 * (monthly_charges > 70)
        + 0.5 * (num_support_tickets >= 3)
        - 0.4 * has_autopay
        - 0.3 * has_tech_support
        - 0.2 * has_streaming
        - 0.01 * tenure_months
    )

    churn_prob = 1 / (1 + np.exp(-churn_score))
    churn = (rng.random(size=n_samples) < churn_prob).astype(int)

    df = pd.DataFrame(
        {
            "age": age,
            "is_senior_citizen": is_senior_citizen,
            "tenure_months": tenure_months,
            "contract_type": contract_type,
            "has_phone_service": has_phone_service,
            "has_internet_service": has_internet_service,
            "has_streaming": has_streaming,
            "has_tech_support": has_tech_support,
            "monthly_charges": monthly_charges.round(2),
            "total_charges": total_charges.round(2),
            "num_support_tickets": num_support_tickets,
            "num_logins_last_month": num_logins_last_month,
            "has_autopay": has_autopay,
            "churn": churn,
        }
    )

    return df


def main():
    base_dir = Path(__file__).resolve().parents[1]
    data_dir = base_dir / "data"
    data_dir.mkdir(exist_ok=True)

    df = generate_synthetic_churn_data()
    output_path = data_dir / "churn_data.csv"
    df.to_csv(output_path, index=False)
    print(f"[OK] Generated dataset at {output_path} with shape {df.shape}")


if __name__ == "__main__":
    main()
