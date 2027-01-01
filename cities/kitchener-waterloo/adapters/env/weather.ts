import { defineAdapter, ts } from '../../../../server/src/core/adapter.ts';
import { CENTER } from '../../../../shared/model.ts';
import { CITY } from '../../../../shared/city.ts';

/**
 * Current weather from Environment Canada's Kitchener city page, observed at Region of Waterloo
 * International Airport. Cloud, precipitation, visibility and snow depth come from Open-Meteo when
 * the city page does not publish them. A feed with this name replaces the engine weather model.
 */
const PAGE = 'https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-82?f=json';
const OM = `https://api.open-meteo.com/v1/forecast?latitude=${CENTER.lat}&longitude=${CENTER.lon}&wind_speed_unit=ms&timeformat=unixtime&timezone=${encodeURIComponent(CITY.tz)}&current=cloud_cover,cloud_cover_low,cloud_cover_mid,cloud_cover_high,precipitation,rain,snowfall,snow_depth,visibility,weather_code,is_day`;
type Wx = 'clear' | 'cloudy' | 'fog' | 'rain' | 'snow' | 'sleet' | 'thunder';

const en = (v: any) => (v && typeof v === 'object' && 'en' in v ? v.en : v);
const num = (v: unknown) => (typeof v === 'number' && Number.isFinite(v) ? v : typeof v === 'string' && v !== '' && Number.isFinite(+v) ? +v : undefined);
const r = (v: number | undefined, n = 1) => (v === undefined ? undefined : Math.round(v * 10 ** n) / 10 ** n);
const pct = (v: unknown) => (num(v) === undefined ? undefined : (num(v) as number) / 100);

function wxOf(text: string, cloud: number): Wx {
  const t = text.toLowerCase();
  if (/thunder/.test(t)) return 'thunder';
  if (/ice pellet|freezing|sleet|hail/.test(t)) return 'sleet';
  if (/snow|blizzard|flurr/.test(t)) return 'snow';
  if (/rain|drizzle|shower/.test(t)) return 'rain';
  if (/fog|mist/.test(t)) return 'fog';
  if (/cloud|overcast/.test(t) || cloud >= 0.6) return 'cloudy';
  return 'clear';
}

export default defineAdapter({
  id: 'weather-now',
  intervalMs: 10 * 60e3,
  staleAfterMs: 90 * 60e3,
  async poll(ctx) {
    const [page, model] = await Promise.allSettled([ctx.json<any>(PAGE), ctx.json<any>(OM)]);
    if (page.status !== 'fulfilled') throw page.reason ?? new Error('no Kitchener city-page observation');
    const cc = page.value?.properties?.currentConditions, t = ts(en(cc?.timestamp));
    if (!cc || !t) throw new Error('city page has no current observation');
    const om = model.status === 'fulfilled' ? model.value?.current : undefined;
    const per = om ? 3600 / (om.interval || 900) : 0;
    const text = String(en(cc.condition) || '');
    const cloud = pct(om?.cloud_cover) ?? ( /cloud|overcast|rain|snow|fog/.test(text.toLowerCase()) ? 0.85 : 0.2 );
    const windKmh = num(en(cc.wind?.speed?.value));
    const out = {
      tempC: r(num(en(cc.temperature?.value))),
      dewC: r(num(en(cc.dewpoint?.value))),
      humidity: r(num(en(cc.relativeHumidity?.value)), 0),
      windMps: windKmh === undefined ? undefined : r(windKmh / 3.6),
      windDir: r(num(en(cc.wind?.bearing?.value)), 0),
      pressureHpa: r(num(en(cc.pressure?.value)) === undefined ? undefined : num(en(cc.pressure?.value))! * 10),
      visibilityM: r(num(om?.visibility), 0),
      cloud: r(cloud, 2), cloudLow: r(pct(om?.cloud_cover_low), 2), cloudMid: r(pct(om?.cloud_cover_mid), 2), cloudHigh: r(pct(om?.cloud_cover_high), 2),
      precipMmH: r(num(om?.precipitation) === undefined ? undefined : om.precipitation * per, 2),
      rainMmH: r(num(om?.rain) === undefined ? undefined : om.rain * per, 2),
      snowMmH: r(num(om?.snowfall) === undefined ? undefined : om.snowfall * 10 * per, 2),
      snowDepthM: r(num(om?.snow_depth), 3),
      text: text || undefined, isDay: om ? om.is_day === 1 : undefined, wx: wxOf(text, cloud),
      sources: ['Environment Canada city page, Kitchener (Waterloo)', om ? 'Open-Meteo current (cloud, precipitation, visibility, snow depth)' : undefined].filter(Boolean),
    };
    ctx.env('weather', Object.fromEntries(Object.entries(out).filter(([, v]) => v !== undefined && v !== null)), t, 'observed');
  },
});
