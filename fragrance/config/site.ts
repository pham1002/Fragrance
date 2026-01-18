export type SiteConfig = typeof siteConfig;

export const siteConfig = {
  name: "Scent Oracle",
  description: "Predict fragrance characteristics from molecular structures using AI",
  navItems: [
    {
      label: "Predict",
      href: "/",
    },
    {
      label: "Search",
      href: "/search",
    },
    {
      label: "Categories",
      href: "/categories",
    },
  ],
  navMenuItems: [
    {
      label: "Predict",
      href: "/",
    },
    {
      label: "Search",
      href: "/search",
    },
    {
      label: "Categories",
      href: "/categories",
    },
  ],
  links: {
    github: "https://github.com",
    docs: "/docs",
  },
};
