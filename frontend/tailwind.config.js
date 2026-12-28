/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        lockton: {
          navy: "#0B2545",
          blue: "#133C73",
          red: "#C8102E",
          light: "#F4F6F9",
        },
      },
    },
  },
  plugins: [],
};
