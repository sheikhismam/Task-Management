/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",  //template at the project
    "./**/templates/**/*.html"  // template inside apps
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}

