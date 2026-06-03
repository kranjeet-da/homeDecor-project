import { Outlet } from "react-router-dom";
import { useState } from "react";

const Layout = ({ ideas, setFilteredIdeas }) => {
    const [searchText, setSearchText] = useState('');
    return (
        <>
            {/* <h1>Interior Design Ideas</h1> */}

            <div className='search'>
                <input type="text"  value={searchText} onChange={(e) => setSearchText(e.target.value)} />
                <button onClick={() => {
                    const filteredIdeas = ideas.filter((idea) => idea.title?.toLowerCase().includes(searchText.toLowerCase()));
                    setFilteredIdeas(filteredIdeas);
                }}>Search</button>
                </div>

            {/* <Outlet /> */}
        </>
    );
};

export default Layout;