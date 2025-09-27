import asyncio
from aiohttp import web
from datetime import datetime

ads = []
ad_id_counter = 1

async def create_ad(request):
    global ad_id_counter
    data = await request.json()
    ad = {
        'id': ad_id_counter,
        'title': data['title'],
        'description': data['description'],
        'created_at': datetime.now().isoformat(),
        'owner': data['owner']
    }
    ads.append(ad)
    ad_id_counter += 1
    return web.json_response(ad, status=201)

async def get_ad(request):
    ad_id = int(request.match_info['ad_id'])
    for ad in ads:
        if ad['id'] == ad_id:
            return web.json_response(ad)
    return web.json_response({'error': 'Not found'}, status=404)

async def delete_ad(request):
    ad_id = int(request.match_info['ad_id'])
    global ads
    ads = [ad for ad in ads if ad['id'] != ad_id]
    return web.Response(status=204)

async def update_ad(request):
    ad_id = int(request.match_info['ad_id'])
    data = await request.json()
    for ad in ads:
        if ad['id'] == ad_id:
            ad['title'] = data.get('title', ad['title'])
            ad['description'] = data.get('description', ad['description'])
            ad['owner'] = data.get('owner', ad['owner'])
            return web.json_response(ad)
    return web.json_response({'error': 'Not found'}, status=404)

app = web.Application()
app.router.add_post('/ad', create_ad)
app.router.add_get('/ad/{ad_id:\d+}', get_ad)
app.router.add_delete('/ad/{ad_id:\d+}', delete_ad)
app.router.add_put('/ad/{ad_id:\d+}', update_ad)

if __name__ == '__main__':
    web.run_app(app)