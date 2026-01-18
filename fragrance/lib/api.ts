const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface PredictionRequest {
  smiles: string;
}

export interface PredictionResponse {
  success: boolean;
  smiles: string;
  molecule_name?: string;
  molecular_formula?: string;
  molecular_weight?: number;
  predictions: Record<string, number>;
  description: string;
  top_categories: string[];
  timestamp?: string;
  error?: string;
}

export interface ValidationRequest {
  smiles: string;
}

export interface ValidationResponse {
  valid: boolean;
  formula?: string;
  molecular_weight?: number;
  num_atoms?: number;
  error?: string;
}

export interface OdorSearchRequest {
  odor_categories: string[];
  limit?: number;
}

export interface MoleculeResult {
  smiles: string;
  name: string;
  odors: string[];
  description: string;
  match_score: number;
}

export interface OdorSearchResponse {
  success: boolean;
  query: string[];
  results: MoleculeResult[];
  total_results: number;
  error?: string;
}

export interface OdorCategoriesResponse {
  categories: string[];
}

class FragranceAPI {
  private async fetchJSON<T>(
    endpoint: string,
    options?: RequestInit
  ): Promise<T> {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers: {
        "Content-Type": "application/json",
        ...options?.headers,
      },
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status} ${response.statusText}`);
    }

    return response.json();
  }

  async predictSmell(smiles: string): Promise<PredictionResponse> {
    return this.fetchJSON<PredictionResponse>("/api/prediction/predict", {
      method: "POST",
      body: JSON.stringify({ smiles }),
    });
  }

  async validateSmiles(smiles: string): Promise<ValidationResponse> {
    return this.fetchJSON<ValidationResponse>("/api/prediction/validate", {
      method: "POST",
      body: JSON.stringify({ smiles }),
    });
  }

  async getOdorCategories(): Promise<OdorCategoriesResponse> {
    return this.fetchJSON<OdorCategoriesResponse>("/api/prediction/categories");
  }

  async searchByOdor(
    odorCategories: string[],
    limit: number = 10
  ): Promise<OdorSearchResponse> {
    return this.fetchJSON<OdorSearchResponse>("/api/search/by-odor", {
      method: "POST",
      body: JSON.stringify({ odor_categories: odorCategories, limit }),
    });
  }
}

export const fragranceAPI = new FragranceAPI();
