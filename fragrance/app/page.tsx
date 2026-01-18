"use client";

import { useState } from "react";
import { Button } from "@heroui/button";
import { Input } from "@heroui/input";
import { Card, CardBody, CardHeader } from "@heroui/card";
import { Chip } from "@heroui/chip";
import { Spinner } from "@heroui/spinner";
import { Divider } from "@heroui/divider";

import { fragranceAPI, PredictionResponse } from "@/lib/api";
import { MoleculeIcon, SparkleIcon, DropletIcon } from "@/components/icons";

const EXAMPLE_MOLECULES = [
  { name: "Ethanol", smiles: "CCO", description: "Simple alcohol" },
  { name: "Geraniol", smiles: "CC(C)=CCCC(C)=CCO", description: "Rose-like floral" },
  { name: "Limonene", smiles: "CC1=CCC(CC1)C(C)=C", description: "Fresh citrus" },
  { name: "Vanillin", smiles: "COC1=CC(C=O)=CC=C1O", description: "Sweet vanilla" },
  { name: "Linalool", smiles: "CC(C)=CCCC(C)(O)C=C", description: "Lavender floral" },
];

export default function Home() {
  const [smiles, setSmiles] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<PredictionResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handlePredict = async () => {
    if (!smiles.trim()) {
      setError("Please enter a SMILES notation");
      return;
    }

    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fragranceAPI.predictSmell(smiles.trim());
      if (response.success) {
        setResult(response);
      } else {
        setError(response.error || "Prediction failed");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred");
    } finally {
      setIsLoading(false);
    }
  };

  const handleExampleClick = (exampleSmiles: string) => {
    setSmiles(exampleSmiles);
    setError(null);
  };

  const getConfidenceColor = (confidence: number): string => {
    if (confidence >= 0.7) return "success";
    if (confidence >= 0.4) return "warning";
    return "default";
  };

  return (
    <div className="fragrance-gradient min-h-[calc(100vh-140px)]">
      <section className="flex flex-col items-center gap-8 py-12">
        {/* Hero Section */}
        <div className="text-center max-w-3xl opacity-0 animate-fade-in-up stagger-1">
          <div className="flex items-center justify-center gap-3 mb-4">
            <DropletIcon size={32} className="text-primary float-animation" />
            <h1 className="text-4xl md:text-5xl font-light tracking-tight">
              Molecular <span className="font-semibold text-primary">Scent</span> Prediction
            </h1>
            <DropletIcon size={32} className="text-primary float-animation" style={{ animationDelay: "0.5s" }} />
          </div>
          <p className="text-default-600 text-lg mt-4 leading-relaxed">
            Enter a molecule&apos;s SMILES notation to predict its fragrance characteristics 
            using our AI-powered analysis.
          </p>
        </div>

        {/* Input Section */}
        <Card className="w-full max-w-2xl fragrance-card opacity-0 animate-fade-in-up stagger-2">
          <CardBody className="gap-6 p-6">
            <div className="flex flex-col gap-4">
              <div className="flex items-center gap-2 text-default-600">
                <MoleculeIcon size={20} />
                <span className="text-sm font-medium uppercase tracking-wider">SMILES Notation</span>
              </div>
              <div className="flex gap-3">
                <Input
                  value={smiles}
                  onChange={(e) => setSmiles(e.target.value)}
                  placeholder="e.g., CCO (ethanol) or CC(C)=CCCC(C)=CCO (geraniol)"
                  size="lg"
                  classNames={{
                    input: "smiles-input text-lg",
                    inputWrapper: "h-14",
                  }}
                  onKeyDown={(e) => e.key === "Enter" && handlePredict()}
                />
                <Button
                  color="primary"
                  size="lg"
                  className="h-14 px-8 font-medium"
                  onClick={handlePredict}
                  isLoading={isLoading}
                  startContent={!isLoading && <SparkleIcon size={18} />}
                >
                  Predict
                </Button>
              </div>
              {error && (
                <p className="text-danger text-sm">{error}</p>
              )}
            </div>

            <Divider className="my-2" />

            {/* Example Molecules */}
            <div>
              <p className="text-sm text-default-500 mb-3">Try these examples:</p>
              <div className="flex flex-wrap gap-2">
                {EXAMPLE_MOLECULES.map((mol) => (
                  <Chip
                    key={mol.smiles}
                    variant="flat"
                    className="cursor-pointer hover:bg-primary/20 transition-colors"
                    onClick={() => handleExampleClick(mol.smiles)}
                  >
                    {mol.name}
                  </Chip>
                ))}
              </div>
            </div>
          </CardBody>
        </Card>

        {/* Loading State */}
        {isLoading && (
          <div className="flex flex-col items-center gap-4 py-8">
            <Spinner size="lg" color="primary" />
            <p className="text-default-500">Analyzing molecular structure...</p>
          </div>
        )}

        {/* Results Section */}
        {result && !isLoading && (
          <div className="w-full max-w-4xl space-y-6 opacity-0 animate-fade-in-up">
            {/* Molecule Info Card */}
            <Card className="fragrance-card">
              <CardHeader className="flex gap-3 px-6 pt-6">
                <div className="p-3 rounded-xl bg-primary/10">
                  <MoleculeIcon size={28} className="text-primary" />
                </div>
                <div className="flex flex-col">
                  <h2 className="text-xl font-semibold">Molecule Analysis</h2>
                  <p className="text-sm text-default-500 font-mono">{result.smiles}</p>
                </div>
              </CardHeader>
              <CardBody className="px-6 pb-6">
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-2">
                  {result.molecular_formula && (
                    <div className="p-4 rounded-lg bg-default-100">
                      <p className="text-xs text-default-500 uppercase tracking-wider">Formula</p>
                      <p className="text-lg font-medium mt-1">{result.molecular_formula}</p>
                    </div>
                  )}
                  {result.molecular_weight && (
                    <div className="p-4 rounded-lg bg-default-100">
                      <p className="text-xs text-default-500 uppercase tracking-wider">Weight</p>
                      <p className="text-lg font-medium mt-1">{result.molecular_weight.toFixed(2)} g/mol</p>
                    </div>
                  )}
                  {result.top_categories.length > 0 && (
                    <div className="p-4 rounded-lg bg-default-100 col-span-2">
                      <p className="text-xs text-default-500 uppercase tracking-wider">Top Scents</p>
                      <div className="flex flex-wrap gap-2 mt-2">
                        {result.top_categories.slice(0, 3).map((cat) => (
                          <Chip key={cat} size="sm" color="primary" variant="flat">
                            {cat}
                          </Chip>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </CardBody>
            </Card>

            {/* Description Card */}
            {result.description && (
              <Card className="fragrance-card">
                <CardBody className="p-6">
                  <div className="flex items-start gap-4">
                    <div className="p-3 rounded-xl bg-secondary/10">
                      <SparkleIcon size={24} className="text-secondary" />
                    </div>
                    <div>
                      <h3 className="text-lg font-semibold mb-2">Scent Profile</h3>
                      <p className="text-default-600 leading-relaxed italic">
                        &ldquo;{result.description}&rdquo;
                      </p>
                    </div>
                  </div>
                </CardBody>
              </Card>
            )}

            {/* Predictions Card */}
            {Object.keys(result.predictions).length > 0 && (
              <Card className="fragrance-card">
                <CardHeader className="px-6 pt-6">
                  <h3 className="text-lg font-semibold">Odor Category Predictions</h3>
                </CardHeader>
                <CardBody className="px-6 pb-6">
                  <div className="space-y-4">
                    {Object.entries(result.predictions)
                      .sort(([, a], [, b]) => b - a)
                      .slice(0, 10)
                      .map(([category, confidence]) => (
                        <div key={category} className="flex items-center gap-4">
                          <div className="w-28 text-sm font-medium capitalize">{category}</div>
                          <div className="flex-1 h-3 bg-default-100 rounded-full overflow-hidden">
                            <div
                              className="confidence-bar h-full"
                              style={{ width: `${confidence * 100}%` }}
                            />
                          </div>
                          <Chip
                            size="sm"
                            color={getConfidenceColor(confidence)}
                            variant="flat"
                            className="min-w-16 text-center"
                          >
                            {(confidence * 100).toFixed(0)}%
                          </Chip>
                        </div>
                      ))}
                  </div>
                </CardBody>
              </Card>
            )}
          </div>
        )}

        {/* Empty State */}
        {!result && !isLoading && !error && (
          <div className="text-center py-12 opacity-0 animate-fade-in-up stagger-3">
            <div className="flex justify-center gap-4 mb-6">
              <DropletIcon size={40} className="text-default-300" />
              <MoleculeIcon size={40} className="text-default-300" />
              <SparkleIcon size={40} className="text-default-300" />
            </div>
            <p className="text-default-400 text-lg">
              Enter a SMILES notation above to discover its fragrance profile
            </p>
          </div>
        )}
      </section>
    </div>
  );
}
