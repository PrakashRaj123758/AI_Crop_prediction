% recommend_crop(N, P, K, Temperature, Humidity, Rainfall, PH, Soil, Crop).

recommend_crop(N, P, K, T, H, R, PH, 'black', rice) :-
    N >= 50, P >= 20, K >= 20, T >= 20, T =< 35, H >= 70, R >= 100, PH >= 5.5, PH =< 7.0.

recommend_crop(N, P, K, T, H, R, PH, 'red', groundnut) :-
    N >= 20, P >= 40, K >= 20, T >= 25, T =< 35, H >= 40, R >= 50, R =< 100, PH >= 6.0, PH =< 6.5.

recommend_crop(N, P, K, T, H, R, PH, 'clay', wheat) :-
    N >= 40, P >= 40, K >= 30, T >= 15, T =< 25, H >= 50, R >= 40, R =< 80, PH >= 6.0, PH =< 7.5.

recommend_crop(N, P, K, T, H, R, PH, 'sandy', maize) :-
    N >= 60, P >= 30, K >= 20, T >= 18, T =< 30, H >= 50, R >= 60, R =< 120, PH >= 5.8, PH =< 7.0.

recommend_crop(N, P, K, T, H, R, PH, 'loamy', cotton) :-
    N >= 30, P >= 30, K >= 30, T >= 21, T =< 32, H >= 50, R >= 70, R =< 110, PH >= 5.8, PH =< 8.0.

recommend_crop(N, P, K, T, H, R, PH, 'black', sugarcane) :-
    N >= 70, P >= 40, K >= 40, T >= 20, T =< 35, H >= 60, R >= 150, R =< 250, PH >= 6.5, PH =< 7.5.

recommend_crop(N, P, K, T, H, R, PH, 'loamy', jute) :-
    N >= 60, P >= 30, K >= 30, T >= 25, T =< 35, H >= 70, R >= 150, R =< 250, PH >= 6.0, PH =< 7.5.

recommend_crop(N, P, K, T, H, R, PH, 'sandy', bajra) :-
    N >= 20, P >= 20, K >= 10, T >= 25, T =< 35, H >= 30, R >= 20, R =< 60, PH >= 5.5, PH =< 8.0.

recommend_crop(N, P, K, T, H, R, PH, 'clay', barley) :-
    N >= 30, P >= 20, K >= 20, T >= 10, T =< 20, H >= 40, R >= 20, R =< 50, PH >= 6.0, PH =< 8.0.

recommend_crop(N, P, K, T, H, R, PH, 'red', ragi) :-
    N >= 20, P >= 20, K >= 10, T >= 20, T =< 30, H >= 40, R >= 50, R =< 100, PH >= 5.5, PH =< 7.0.

% recommend_fertilizer(Crop, Soil, Fertilizer).
recommend_fertilizer(rice, 'black', 'High Nitrogen Urea (46-0-0)').
recommend_fertilizer(groundnut, 'red', 'Gypsum & Phosphorus Mix').
recommend_fertilizer(wheat, 'clay', 'Phosphorus-rich NPK (10-26-26)').
recommend_fertilizer(maize, 'sandy', 'Organic Compost + Zinc Sulphate').
recommend_fertilizer(cotton, 'loamy', 'Potassium Sulphate (0-0-50)').
recommend_fertilizer(sugarcane, 'black', 'Heavy Nitrogen & Potassium Mix').
recommend_fertilizer(jute, 'loamy', 'Ammonium Sulphate').
recommend_fertilizer(bajra, 'sandy', 'DAP (Diammonium Phosphate)').
recommend_fertilizer(barley, 'clay', 'Standard NPK (20-20-20)').
recommend_fertilizer(ragi, 'red', 'Urea + Farmyard Manure').
