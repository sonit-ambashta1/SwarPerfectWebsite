import { useState, useEffect } from "react"
import VideoCard from "../components/VideoCard";

const Dashboard = () => {
    const [videos, setVideos] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    async function fetchVideos(){
        try {
            const baseUrl = import.meta.env.VITE_CLOUDFRONT_DISTRIBUTION_LINK;
            const link = baseUrl ? `${baseUrl}/filtered_videos.json` : "/filtered_videos.json";

            const response = await fetch(link);
            if (!response.ok) {
                throw new Error(`Failed to load videos (${response.status})`);
            }
            const video_list = await response.json();

            const normalizedVideos = video_list.map((video) => ({
                id: video.video_id ?? video.id,
                url: video.thumbnail_url ?? video.url,
                title: video.title,
                description: video.description,
                date_published: video.publish_date ?? video.date_published,
            }));

            setVideos(normalizedVideos);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    }

    useEffect(() => {
        fetchVideos();
    }, []);

    return (
        <main className="min-h-screen bg-slate-950 text-slate-100">
            <div className="mx-auto flex min-h-screen max-w-7xl flex-col gap-10 px-4 py-8 sm:px-6 lg:px-8">
                <div className="inline-flex items-center gap-2 rounded-full border border-violet-500/20 bg-violet-500/5 px-4 py-2">
                    <span className="h-2 w-2 rounded-full bg-violet-400"></span>
                    <span className="text-sm text-slate-300">
                        {loading ? "Loading tracks…" : `${videos.length} tracks available`}
                    </span>
                </div>
                <header className="space-y-4">
                    <div className="max-w-3xl space-y-3">
                        <p className="text-xs font-semibold uppercase tracking-[0.3em] text-violet-300/80">Swar Perfect</p>
                        <h1 className="text-3xl font-semibold tracking-tight text-white sm:text-4xl">
                            With timed singing practice, you can improve your singing skills and become a better singer. Look here for a collection of tracks that we have uploaded.
                        </h1>
                        <p className="max-w-2xl text-sm leading-7 text-slate-400 sm:text-base">
                            Searchbar coming soon.
                        </p>
                    </div>
                </header>
                <section className="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
                    {error ? (
                        <p className="col-span-full text-center text-sm text-red-400">{error}</p>
                    ) : loading ? (
                        <p className="col-span-full text-center text-sm text-slate-400">Loading…</p>
                    ) : videos.length === 0 ? (
                        <p className="col-span-full text-center text-sm text-slate-400">No tracks found.</p>
                    ) : (
                        videos.map((video) => (
                            <VideoCard
                                key={video.id}
                                url={video.url}
                                title={video.title}
                                description={video.description}
                                date_published={video.date_published}
                                id={video.id}
                            />
                        ))
                    )}
                </section>
            </div>
        </main>
    )
}
export default Dashboard