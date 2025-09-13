# Tactical Operations Dashboard

A tactical command and control system built with Next.js, TypeScript, and Prisma.

## Features
- Agent management
- Operations dashboard
- Intelligence and systems modules
- Modern UI with reusable components

## Getting Started

### Prerequisites
- Node.js (v18 or newer recommended)
- npm or yarn

### Installation
1. Clone the repository:
   ```sh
   git clone <your-repo-url>
   cd Frontend_Workshop
   ```
2. Install dependencies:
   ```sh
   npm install
   # or
   yarn install
   ```
3. Set up the database:
   - Edit `.env` with your database connection string (SQLite by default).
   - Run Prisma migrations:
     ```sh
     npx prisma migrate dev
     ```
   - (Optional) Seed the database:
     ```sh
     npx ts-node db/seed.ts
     ```

### Running the App
```sh
npm run dev
# or
yarn dev
```

The app will be available at [http://localhost:3000](http://localhost:3000).

## Project Structure
- `app/` - Next.js app directory
- `components/` - Reusable UI components
- `db/` - Prisma schema and seed scripts
- `features/` - Feature modules
- `lib/` - Utilities and database client

## License
MIT
