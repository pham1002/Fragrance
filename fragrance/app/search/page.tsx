"use client";

import { useState, useEffect } from "react";
import { Button } from "@heroui/button";
import { Card, CardBody, CardHeader } from "@heroui/card";
import { Chip } from "@heroui/chip";
import { Spinner } from "@heroui/spinner";
import { Slider } from "@heroui/slider";

import { fragranceAPI, OdorSearchResponse, MoleculeResult } from "@/lib/api";
import { SearchOdorIcon, MoleculeIcon, FlowerIcon, DropletIcon } from "@/components/icons";

export default function SearchPage() {
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategories, setSelectedCategories] = useState<string[]>([]);
  const [limit, setLimit] = useState<number>(10);
  const [isLoading, setIsLoading] = useState(false);
  const [isFetchingCategories, setIsFetchingCategories] = useState(true);
  const [results, setResults] = useState<OdorSearchResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await fragranceAPI.getOdorCategories();
        setCategories(response.categories);
      } catch (err) {
        setError("Failed to load odor categories");
      } finally {
        setIsFetchingCategories(false);
      }
    };
    fetchCategories();
  }, []);

  const toggleCategory = (category: string) => {
    setSelectedCategories((prev) =>
      prev.includes(category)
        ? prev.filter((c) => c !== category)
        : [...prev, category]
    );
  };

  const handleSearch = async () => {
    if (selectedCategories.length === 0) {
      setError("Please select at least one odor category");
      return;
    }

    setIsLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await fragranceAPI.searchByOdor(selectedCategories, limit);
      if (response.success) {
        setResults(response);
      } else {
        setError(response.error || "Search failed");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "An error occurred");
    } finally {
      setIsLoading(false);
    }
  };

  const clearSelection = () => {
    setSelectedCategories([]);
    setResults(null);
    setError(null);
  };

  return (
    <div className="fragrance-gradient min-h-[calc(100vh-140px)]">
      <section className="flex flex-col items-center gap-8 py-12">
        {/* Hero Section */}
        <div className="text-center max-w-3xl opacity-0 animate-fade-in-up stagger-1">
          <div className="flex items-center justify-center gap-3 mb-4">
            <SearchOdorIcon size={32} className="text-primary" />
            <h1 className="text-4xl md:text-5xl font-light tracking-tight">
              Search by <span className="font-semibold text-primary">Scent</span>
            </h1>
          </div>
          <p className="text-default-600 text-lg mt-4 leading-relaxed">
            Select odor categories to discover molecules with matching fragrance profiles.
          </p>
        </div>

        {/* Category Selection Card */}
        <Card className="w-full max-w-4xl fragrance-card opacity-0 animate-fade-in-up stagger-2">
          <CardHeader className="flex justify-between items-center px-6 pt-6">
            <div className="flex items-center gap-2">
              <FlowerIcon size={20} className="text-primary" />
              <h2 className="text-lg font-semibold">Select Odor Categories</h2>
            </div>
            {selectedCategories.length > 0 && (
              <Button
                size="sm"
                variant="light"
                color="danger"
                onClick={clearSelection}
              >
                Clear All
              </Button>
            )}
          </CardHeader>
          <CardBody className="px-6 pb-6">
            {isFetchingCategories ? (
              <div className="flex justify-center py-8">
                <Spinner size="lg" color="primary" />
              </div>
            ) : (
              <>
                <div className="flex flex-wrap gap-2 mb-6">
                  {categories.map((category) => (
                    <Chip
                      key={category}
                      variant={selectedCategories.includes(category) ? "solid" : "bordered"}
                      color={selectedCategories.includes(category) ? "primary" : "default"}
                      className="cursor-pointer transition-all hover:scale-105"
                      onClick={() => toggleCategory(category)}
                    >
                      {category}
                    </Chip>
                  ))}
                </div>

                {selectedCategories.length > 0 && (
                  <div className="mb-6 p-4 rounded-lg bg-primary/5 border border-primary/20">
                    <p className="text-sm text-default-600 mb-2">Selected categories:</p>
                    <div className="flex flex-wrap gap-2">
                      {selectedCategories.map((cat) => (
                        <Chip
                          key={cat}
                          color="primary"
                          variant="flat"
                          onClose={() => toggleCategory(cat)}
                        >
                          {cat}
                        </Chip>
                      ))}
                    </div>
                  </div>
                )}

                <div className="flex flex-col sm:flex-row items-start sm:items-center gap-6">
                  <div className="flex-1 w-full sm:max-w-xs">
                    <p className="text-sm text-default-600 mb-2">Results limit: {limit}</p>
                    <Slider
                      size="sm"
                      step={5}
                      minValue={5}
                      maxValue={50}
                      value={limit}
                      onChange={(val) => setLimit(val as number)}
                      className="max-w-xs"
                      color="primary"
                    />
                  </div>
                  <Button
                    color="primary"
                    size="lg"
                    className="px-8 font-medium"
                    onClick={handleSearch}
                    isLoading={isLoading}
                    isDisabled={selectedCategories.length === 0}
                    startContent={!isLoading && <SearchOdorIcon size={18} />}
                  >
                    Search Molecules
                  </Button>
                </div>

                {error && (
                  <p className="text-danger text-sm mt-4">{error}</p>
                )}
              </>
            )}
          </CardBody>
        </Card>

        {/* Loading State */}
        {isLoading && (
          <div className="flex flex-col items-center gap-4 py-8">
            <Spinner size="lg" color="primary" />
            <p className="text-default-500">Searching for matching molecules...</p>
          </div>
        )}

        {/* Results Section */}
        {results && !isLoading && (
          <div className="w-full max-w-4xl space-y-4 opacity-0 animate-fade-in-up">
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-semibold">
                Found {results.total_results} molecule{results.total_results !== 1 ? "s" : ""}
              </h3>
              <Chip variant="flat" color="primary">
                Matching: {results.query.join(", ")}
              </Chip>
            </div>

            {results.results.length === 0 ? (
              <Card className="fragrance-card">
                <CardBody className="p-8 text-center">
                  <DropletIcon size={48} className="mx-auto text-default-300 mb-4" />
                  <p className="text-default-500">
                    No molecules found matching your selected categories.
                  </p>
                  <p className="text-default-400 text-sm mt-2">
                    Try selecting different or fewer categories.
                  </p>
                </CardBody>
              </Card>
            ) : (
              <div className="grid gap-4">
                {results.results.map((molecule: MoleculeResult, index: number) => (
                  <MoleculeCard key={molecule.smiles} molecule={molecule} index={index} />
                ))}
              </div>
            )}
          </div>
        )}

        {/* Empty State */}
        {!results && !isLoading && !isFetchingCategories && (
          <div className="text-center py-8 opacity-0 animate-fade-in-up stagger-3">
            <div className="flex justify-center gap-4 mb-6">
              <FlowerIcon size={40} className="text-default-300" />
              <SearchOdorIcon size={40} className="text-default-300" />
            </div>
            <p className="text-default-400 text-lg">
              Select odor categories above to find matching molecules
            </p>
          </div>
        )}
      </section>
    </div>
  );
}

function MoleculeCard({ molecule, index }: { molecule: MoleculeResult; index: number }) {
  const matchPercentage = (molecule.match_score * 100).toFixed(0);

  return (
    <Card 
      className="fragrance-card opacity-0 animate-fade-in-up"
      style={{ animationDelay: `${index * 0.1}s` }}
    >
      <CardBody className="p-6">
        <div className="flex flex-col md:flex-row md:items-start gap-4">
          <div className="p-3 rounded-xl bg-primary/10 self-start">
            <MoleculeIcon size={28} className="text-primary" />
          </div>
          
          <div className="flex-1 min-w-0">
            <div className="flex items-start justify-between gap-4 mb-2">
              <div>
                <h4 className="text-lg font-semibold">{molecule.name}</h4>
                <p className="text-sm text-default-500 font-mono truncate">{molecule.smiles}</p>
              </div>
              <Chip 
                color="success" 
                variant="flat"
                className="shrink-0"
              >
                {matchPercentage}% match
              </Chip>
            </div>
            
            <p className="text-default-600 mb-3">{molecule.description}</p>
            
            <div className="flex flex-wrap gap-2">
              {molecule.odors.map((odor) => (
                <Chip key={odor} size="sm" variant="bordered">
                  {odor}
                </Chip>
              ))}
            </div>
          </div>
        </div>
      </CardBody>
    </Card>
  );
}
