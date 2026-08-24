import { NavLink } from "react-router-dom";

const Navbar = () => {
    return (
        <nav className="sticky top-0 z-10 border-b border-violet-300/30 bg-slate-800/95 px-4 py-3 text-slate-100 shadow-lg shadow-slate-950/20 backdrop-blur sm:px-6">
            <div className="mx-auto flex max-w-7xl flex-wrap items-center gap-2 sm:gap-3">
                <NavLink
                    to="/"
                    end
                    className={({ isActive }) => `mr-auto rounded-lg px-3 py-2 text-sm font-semibold tracking-wide transition-colors ${isActive ? "bg-violet-300 text-slate-950" : "text-violet-100 hover:bg-slate-700 hover:text-white"}`}
                >
                    Swar Perfect
                </NavLink>
                <NavLink
                    to="/"
                    end
                    className={({ isActive }) => `rounded-lg px-3 py-2 text-sm font-medium transition-colors ${isActive ? "bg-slate-600 text-white" : "text-slate-300 hover:bg-slate-700 hover:text-white"}`}
                >
                    Dashboard
                </NavLink>
                <NavLink
                    to="/practice"
                    className={({ isActive }) => `rounded-lg px-3 py-2 text-sm font-medium transition-colors ${isActive ? "bg-slate-600 text-white" : "text-slate-300 hover:bg-slate-700 hover:text-white"}`}
                >
                    Practice
                </NavLink>
                <NavLink
                    to="/tool"
                    className={({ isActive }) => `rounded-lg px-3 py-2 text-sm font-medium transition-colors ${isActive ? "bg-slate-600 text-white" : "text-slate-300 hover:bg-slate-700 hover:text-white"}`}
                >
                    Singing Feedback Tool
                </NavLink>
            </div>
        </nav>
    )
}
export default Navbar;