"use client";

import { useState, useEffect } from "react";
import { Card, CardBody } from "@heroui/card";
import { Chip } from "@heroui/chip";
import { Spinner } from "@heroui/spinner";

import { fragranceAPI } from "@/lib/api";
import { FlowerIcon, CitrusIcon, WoodIcon, DropletIcon } from "@/components/icons";

// Category metadata for enhanced display
const CATEGORY_INFO: Record<string, { icon: React.ReactNode; color: string; description: string }> = {
  floral: { 
    icon: <FlowerIcon size={24} />, 
    color: "bg-pink-100 dark:bg-pink-900/30 text-pink-600 dark:text-pink-400",
    description: "Rose, jasmine, lily, and other flower scents"
  },
  citrus: { 
    icon: <CitrusIcon size={24} />, 
    color: "bg-yellow-100 dark:bg-yellow-900/30 text-yellow-600 dark:text-yellow-400",
    description: "Lemon, orange, grapefruit, and bergamot notes"
  },
  woody: { 
    icon: <WoodIcon size={24} />, 
    color: "bg-amber-100 dark:bg-amber-900/30 text-amber-700 dark:text-amber-400",
    description: "Sandalwood, cedar, and vetiver tones"
  },
  sweet: { 
    icon: <DropletIcon size={24} />, 
    color: "bg-purple-100 dark:bg-purple-900/30 text-purple-600 dark:text-purple-400",
    description: "Vanilla, caramel, and honey-like sweetness"
  },
  fresh: { 
    icon: <DropletIcon size={24} />, 
    color: "bg-cyan-100 dark:bg-cyan-900/30 text-cyan-600 dark:text-cyan-400",
    description: "Clean, aquatic, and ozonic freshness"
  },
  spicy: { 
    icon: <DropletIcon size={24} />, 
    color: "bg-red-100 dark:bg-red-900/30 text-red-600 dark:text-red-400",
    description: "Pepper, cinnamon, and clove warmth"
  },
  herbal: { 
    icon: <FlowerIcon size={24} />, 
    color: "bg-green-100 dark:bg-green-900/30 text-green-600 dark:text-green-400",
    description: "Basil, thyme, lavender, and mint"
  },
  fruity: { 
    icon: <CitrusIcon size={24} />, 
    color: "bg-orange-100 dark:bg-orange-900/30 text-orange-600 dark:text-orange-400",
    description: "Apple, peach, berry, and tropical fruits"
  },
  musky: { 
    icon: <DropletIcon size={24} />, 
    color: "bg-stone-200 dark:bg-stone-800/50 text-stone-600 dark:text-stone-400",
    description: "Warm, sensual, and animalic base notes"
  },
  green: { 
    icon: <FlowerIcon size={24} />, 
    color: "bg-emerald-100 dark:bg-emerald-900/30 text-emerald-600 dark:text-emerald-400",
    description: "Grass, leaves, and fresh-cut stems"
  },
};

const getDefaultInfo = (category: string) => ({
  icon: <DropletIcon size={24} />,
  color: "bg-default-100 text-default-600",
  description: `${category.charAt(0).toUpperCase() + category.slice(1)} fragrance notes`
});

export default function CategoriesPage() {
  const [categories, setCategories] = useState<string[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await fragranceAPI.getOdorCategories();
        setCategories(response.categories);
      } catch (err) {
        setError("Failed to load odor categories");
      } finally {
        setIsLoading(false);
      }
    };
    fetchCategories();
  }, []);

  return (
    <div className="fragrance-gradient min-h-[calc(100vh-140px)]">
      <section className="flex flex-col items-center gap-8 py-12">
        {/* Hero Section */}
        <div className="text-center max-w-3xl opacity-0 animate-fade-in-up stagger-1">
          <div className="flex items-center justify-center gap-3 mb-4">
            <FlowerIcon size={32} className="text-primary" />
            <h1 className="text-4xl md:text-5xl font-light tracking-tight">
              Odor <span className="font-semibold text-primary">Categories</span>
            </h1>
          </div>
          <p className="text-default-600 text-lg mt-4 leading-relaxed">
            Explore the fragrance categories our AI can detect and predict from molecular structures.
          </p>
        </div>

        {/* Loading State */}
        {isLoading && (
          <div className="flex flex-col items-center gap-4 py-12">
            <Spinner size="lg" color="primary" />
            <p className="text-default-500">Loading categories...</p>
          </div>
        )}

        {/* Error State */}
        {error && (
          <Card className="max-w-md fragrance-card">
            <CardBody className="p-6 text-center">
              <p className="text-danger">{error}</p>
            </CardBody>
          </Card>
        )}

        {/* Categories Grid */}
        {!isLoading && !error && (
          <div className="w-full max-w-5xl">
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {categories.map((category, index) => {
                const info = CATEGORY_INFO[category.toLowerCase()] || getDefaultInfo(category);
                return (
                  <Card
                    key={category}
                    className="fragrance-card opacity-0 animate-fade-in-up"
                    style={{ animationDelay: `${index * 0.05}s` }}
                  >
                    <CardBody className="p-5">
                      <div className="flex items-start gap-4">
                        <div className={`p-3 rounded-xl ${info.color}`}>
                          {info.icon}
                        </div>
                        <div className="flex-1">
                          <h3 className="text-lg font-semibold capitalize mb-1">{category}</h3>
                          <p className="text-sm text-default-500">{info.description}</p>
                        </div>
                      </div>
                    </CardBody>
                  </Card>
                );
              })}
            </div>

            {/* Summary */}
            <div className="mt-8 text-center opacity-0 animate-fade-in-up" style={{ animationDelay: "0.5s" }}>
              <Chip size="lg" variant="flat" color="primary">
                {categories.length} Categories Available
              </Chip>
            </div>
          </div>
        )}

        {/* Info Section */}
        <Card className="w-full max-w-3xl fragrance-card opacity-0 animate-fade-in-up" style={{ animationDelay: "0.6s" }}>
          <CardBody className="p-6">
            <h3 className="text-lg font-semibold mb-3">How It Works</h3>
            <p className="text-default-600 leading-relaxed">
              Our AI model analyzes molecular structures using SMILES notation to predict which 
              fragrance categories a molecule is likely to exhibit. The model was trained on 
              thousands of known fragrance molecules and their olfactory properties.
            </p>
            <div className="mt-4 flex flex-wrap gap-2">
              <Chip size="sm" variant="bordered">Machine Learning</Chip>
              <Chip size="sm" variant="bordered">Molecular Analysis</Chip>
              <Chip size="sm" variant="bordered">SMILES Notation</Chip>
              <Chip size="sm" variant="bordered">Olfactory Prediction</Chip>
            </div>
          </CardBody>
        </Card>
      </section>
    </div>
  );
}
