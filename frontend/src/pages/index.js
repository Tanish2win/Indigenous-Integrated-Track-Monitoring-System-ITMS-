import Head from 'next/head'
import Navbar from '../components/Navbar'
import { useState } from 'react'


export default function Home() {
const [message, setMessage] = useState('')


async function pingBackend() {
try {
const res = await fetch('http://localhost:8000/')
const data = await res.json()
setMessage(data.message)
} catch (e) {
setMessage('Could not reach backend')
}
}


return (
<div>
<Head>
<title>ITMS Dashboard</title>
</Head>
<Navbar />
<main className="p-8 max-w-4xl mx-auto">
<h1 className="text-3xl font-bold mb-4">🚄 ITMS Project Dashboard</h1>
<p className="mb-4">Starter frontend for Integrated Track Monitoring System.</p>
<button onClick={pingBackend} className="px-4 py-2 bg-blue-600 text-white rounded">Connect Backend</button>
{message && <p className="mt-4">{message}</p>}
</main>
</div>
)
}
