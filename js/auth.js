// js/auth.js
import "./mobile_nav.js";
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.8.0/firebase-app.js";
import {
    getAuth,
    createUserWithEmailAndPassword,
    signInWithEmailAndPassword,
    sendPasswordResetEmail,
    onAuthStateChanged,
    signOut,
    updateProfile
} from "https://www.gstatic.com/firebasejs/10.8.0/firebase-auth.js";
import {
    configureProgressApp,
    initUserProgressSync,
    clearSessionProgress,
    subscribeProgress,
    getSolvedEntries,
    getTotalSolvedCount,
    getStreakData,
    markProblemSolved,
    isAuthenticated,
    GUEST_SAMPLE_PROBLEMS,
    GUEST_SAMPLE_LIMIT,
    getViewedGuestSamples,
    getGuestSampleCount,
    hasReachedGuestProblemLimit
} from "./progress.js";

const firebaseConfig = {
    apiKey: "AIzaSyBZT_CK1nA24qYSzkQ2iNCwCDPiouR-uv8",
    authDomain: "supernova-auth-92414.firebaseapp.com",
    databaseURL: "https://supernova-auth-92414-default-rtdb.europe-west1.firebasedatabase.app/",
    projectId: "supernova-auth-92414",
    storageBucket: "supernova-auth-92414.firebasestorage.app",
    messagingSenderId: "761827551286",
    appId: "1:761827551286:web:e4bdb744264402c1f61097"
};

const app = initializeApp(firebaseConfig);
configureProgressApp(app);
export const auth = getAuth(app);
export { app };

let currentUser = null;
let userProgress = [];
let progressChart = null;

// 14 Days in Milliseconds (2 Weeks)
const COOLDOWN_MS = 14 * 24 * 60 * 60 * 1000;

export const difficultyMap = {
    // --- POTD Rotations (19.10.2026 - 06.01.2027) ---
    'potd_2026_10_19': 'medium',
    'potd_2026_10_20': 'medium',
    'potd_2026_10_21': 'easy',
    'potd_2026_10_22': 'medium',
    'potd_2026_10_23': 'easy',
    'potd_2026_10_24': 'easy',
    'potd_2026_10_25': 'easy',
    'potd_2026_10_26': 'easy',
    'potd_2026_10_27': 'easy',
    'potd_2026_10_28': 'easy',
    'potd_2026_10_29': 'easy',
    'potd_2026_10_30': 'easy',
    'potd_2026_10_31': 'easy',
    'potd_2026_11_01': 'easy',
    'potd_2026_11_02': 'easy',
    'potd_2026_11_03': 'easy',
    'potd_2026_11_04': 'medium',
    'potd_2026_11_05': 'easy',
    'potd_2026_11_06': 'medium',
    'potd_2026_11_07': 'easy',
    'potd_2026_11_08': 'easy',
    'potd_2026_11_09': 'medium',
    'potd_2026_11_10': 'medium',
    'potd_2026_11_11': 'medium',
    'potd_2026_11_12': 'medium',
    'potd_2026_11_13': 'medium',
    'potd_2026_11_14': 'medium',
    'potd_2026_11_15': 'medium',
    'potd_2026_11_16': 'medium',
    'potd_2026_11_17': 'medium',
    'potd_2026_11_18': 'medium',
    'potd_2026_11_19': 'medium',
    'potd_2026_11_20': 'easy',
    'potd_2026_11_21': 'medium',
    'potd_2026_11_22': 'medium',
    'potd_2026_11_23': 'easy',
    'potd_2026_11_24': 'medium',
    'potd_2026_11_25': 'easy',
    'potd_2026_11_26': 'medium',
    'potd_2026_11_27': 'medium',
    'potd_2026_11_28': 'hard',
    'potd_2026_11_29': 'hard',
    'potd_2026_11_30': 'easy',
    'potd_2026_12_01': 'easy',
    'potd_2026_12_02': 'easy',
    'potd_2026_12_03': 'easy',
    'potd_2026_12_04': 'easy',
    'potd_2026_12_05': 'easy',
    'potd_2026_12_06': 'easy',
    'potd_2026_12_07': 'medium',
    'potd_2026_12_08': 'easy',
    'potd_2026_12_09': 'medium',
    'potd_2026_12_10': 'medium',
    'potd_2026_12_11': 'medium',
    'potd_2026_12_12': 'medium',
    'potd_2026_12_13': 'medium',
    'potd_2026_12_14': 'easy',
    'potd_2026_12_15': 'medium',
    'potd_2026_12_16': 'easy',
    'potd_2026_12_17': 'medium',
    'potd_2026_12_18': 'hard',
    'potd_2026_12_19': 'medium',
    'potd_2026_12_20': 'hard',
    'potd_2026_12_21': 'easy',
    'potd_2026_12_22': 'medium',
    'potd_2026_12_23': 'easy',
    'potd_2026_12_24': 'medium',
    'potd_2026_12_25': 'hard',
    'potd_2026_12_26': 'medium',
    'potd_2026_12_27': 'hard',
    'potd_2026_12_28': 'easy',
    'potd_2026_12_29': 'easy',
    'potd_2026_12_30': 'easy',
    'potd_2026_12_31': 'easy',
    'potd_2027_01_01': 'easy',
    'potd_2027_01_02': 'easy',
    'potd_2027_01_03': 'easy',
    'potd_2027_01_04': 'easy',
    'potd_2027_01_05': 'medium',
    'potd_2027_01_06': 'hard',
    'potd_2027_01_07': 'hard',
    'potd_2027_01_08': 'hard',
    'potd_2027_01_09': 'hard',
    'potd_2027_01_10': 'hard',
    'potd_2027_01_11': 'medium',
    'potd_2027_01_12': 'medium',
    'potd_2027_01_13': 'hard',
    'potd_2027_01_14': 'hard',

    // --- POTW & POTM Rotations ---
    'potw_2026_w1': 'medium',
    'potw_2026_w2': 'hard',
    'potw_2026_w3': 'hard',
    'potw_2026_w4': 'hard',
    'potw_2026_w5': 'hard',
    'potw_2026_w6': 'hard',
    'potw_2026_w7': 'hard',
    'potw_2026_w8': 'hard',
    'potw_2026_w9': 'hard',
    'potw_2026_w10': 'hard',
    'potw_2026_w11': 'medium',
    'potw_2027_w12': 'hard',
    'potm_2026_m1': 'hard',
    'potm_2026_m2': 'hard',

    // --- Winter Observatory Edition: 12 Nights of Astrophysics (Dec 21, 2026 - Jan 1, 2027) ---
    'christmas2026_night_01': 'easy',
    'christmas2026_night_02': 'easy',
    'christmas2026_night_03': 'medium',
    'christmas2026_night_04': 'medium',
    'christmas2026_night_05': 'medium',
    'christmas2026_night_06': 'medium',
    'christmas2026_night_07': 'medium',
    'christmas2026_night_08': 'easy',
    'christmas2026_night_09': 'hard',
    'christmas2026_night_10': 'easy',
    'christmas2026_night_11': 'medium',
    'christmas2026_night_12': 'hard',

    // --- USAAAO 2026 (Q1 - Q30) ---
    'q1_usaaao_2026': 'easy',
    'q2_usaaao_2026': 'theory',
    'q3_usaaao_2026': 'easy',
    'q4_usaaao_2026': 'easy',
    'q5_usaaao_2026': 'easy',
    'q6_usaaao_2026': 'easy',
    'q7_usaaao_2026': 'easy',
    'q8_usaaao_2026': 'easy',
    'q9_usaaao_2026': 'easy',
    'q10_usaaao_2026': 'easy',
    'q11_usaaao_2026': 'easy',
    'q12_usaaao_2026': 'easy',
    'q13_usaaao_2026': 'easy',
    'q14_usaaao_2026': 'theory',
    'q15_usaaao_2026': 'easy',
    'q16_usaaao_2026': 'easy',
    'q17_usaaao_2026': 'easy',
    'q18_usaaao_2026': 'easy',
    'q19_usaaao_2026': 'easy',
    'q20_usaaao_2026': 'easy',
    'q21_usaaao_2026': 'easy',
    'q22_usaaao_2026': 'easy',
    'q23_usaaao_2026': 'theory',
    'q24_usaaao_2026': 'easy',
    'q25_usaaao_2026': 'easy',
    'q26_usaaao_2026': 'easy',
    'q27_usaaao_2026': 'easy',
    'q28_usaaao_2026': 'easy',
    'q29_usaaao_2026': 'easy',
    'q30_usaaao_2026': 'theory',

    // --- USAAAO 2025 (Q1 - Q30) ---
    'q1_usaaao_2025': 'easy',
    'q2_3_usaaao_2025': 'easy',
    'q2-3_usaaao_2025': 'easy',
    'q4_usaaao_2025': 'easy',
    'q5_usaaao_2025': 'easy',
    'q6_usaaao_2025': 'easy',
    'q7_usaaao_2025': 'easy',
    'q8_usaaao_2025': 'theory',
    'q9_usaaao_2025': 'theory',
    'q10_usaaao_2025': 'easy',
    'q11_12_usaaao_2025': 'easy',
    'q11-12_usaaao_2025': 'easy',
    'q13_usaaao_2025': 'easy',
    'q14_16_usaaao_2025': 'easy',
    'q14-16_usaaao_2025': 'easy',
    'q17_usaaao_2025': 'easy',
    'q18_usaaao_2025': 'easy',
    'q19_usaaao_2025': 'theory',
    'q20_usaaao_2025': 'easy',
    'q21_usaaao_2025': 'easy',
    'q22_usaaao_2025': 'easy',
    'q23_usaaao_2025': 'easy',
    'q24_usaaao_2025': 'theory',
    'q25_usaaao_2025': 'easy',
    'q26_usaaao_2025': 'easy',
    'q27_usaaao_2025': 'easy',
    'q28_usaaao_2025': 'easy',
    'q29_usaaao_2025': 'easy',
    'q30_usaaao_2025': 'easy',

    // --- USAAAO 2024 (Q1 - Q30) ---
    'q1_usaaao_2024': 'easy',
    'q2_usaaao_2024': 'theory',
    'q3_usaaao_2024': 'easy',
    'q4_usaaao_2024': 'easy',
    'q5_usaaao_2024': 'easy',
    'q6_usaaao_2024': 'easy',
    'q7_usaaao_2024': 'easy',
    'q8_usaaao_2024': 'easy',
    'q9_usaaao_2024': 'easy',
    'q10_usaaao_2024': 'easy',
    'q11_12_usaaao_2024': 'easy',
    'q11-12_usaaao_2024': 'easy',
    'q13_usaaao_2024': 'easy',
    'q14_usaaao_2024': 'easy',
    'q15_usaaao_2024': 'easy',
    'q16_usaaao_2024': 'easy',
    'q17_usaaao_2024': 'easy',
    'q18_19_usaaao_2024': 'easy',
    'q18-19_usaaao_2024': 'easy',
    'q20_usaaao_2024': 'easy',
    'q21_usaaao_2024': 'easy',
    'q22_usaaao_2024': 'easy',
    'q23_usaaao_2024': 'easy',
    'q24_usaaao_2024': 'easy',
    'q25_usaaao_2024': 'easy',
    'q26_usaaao_2024': 'easy',
    'q27_usaaao_2024': 'easy',
    'q28_usaaao_2024': 'easy',
    'q29_30_usaaao_2024': 'easy',
    'q29-30_usaaao_2024': 'easy',

    // --- USAAAO 2023 (Q1 - Q30) ---
    'q1_usaaao_2023': 'easy',
    'q2_usaaao_2023': 'easy',
    'q3_usaaao_2023': 'easy',
    'q4_usaaao_2023': 'easy',
    'q5_usaaao_2023': 'easy',
    'q6_usaaao_2023': 'easy',
    'q7_usaaao_2023': 'theory',
    'q8_usaaao_2023': 'easy',
    'q9_usaaao_2023': 'easy',
    'q10_usaaao_2023': 'easy',
    'q11_usaaao_2023': 'easy',
    'q12_usaaao_2023': 'easy',
    'q13_usaaao_2023': 'easy',
    'q14_usaaao_2023': 'easy',
    'q15_usaaao_2023': 'easy',
    'q16_usaaao_2023': 'easy',
    'q17_18_usaaao_2023': 'easy',
    'q17-18_usaaao_2023': 'easy',
    'q19_usaaao_2023': 'easy',
    'q20_usaaao_2023': 'theory',
    'q21_usaaao_2023': 'easy',
    'q22_usaaao_2023': 'easy',
    'q23_usaaao_2023': 'easy',
    'q24_usaaao_2023': 'easy',
    'q25_usaaao_2023': 'easy',
    'q26_usaaao_2023': 'easy',
    'q27_usaaao_2023': 'easy',
    'q28_usaaao_2023': 'easy',
    'q29_30_usaaao_2023': 'easy',
    'q29-30_usaaao_2023': 'easy',

    // --- USAAAO 2022 ---
    'q1_usaaao_2022': 'theory',
    'q2_usaaao_2022': 'easy',
    'q3_usaaao_2022': 'easy',
    'q4_usaaao_2022': 'easy',
    'q5_usaaao_2022': 'easy',
    'q6_usaaao_2022': 'easy',
    'q7_usaaao_2022': 'easy',
    'q8_usaaao_2022': 'easy',
    'q9_usaaao_2022': 'easy',
    'q10_usaaao_2022': 'easy',
    'q11_usaaao_2022': 'easy',
    'q12_usaaao_2022': 'theory',
    'q13_usaaao_2022': 'easy',
    'q14_usaaao_2022': 'easy',
    'q15_usaaao_2022': 'easy',
    'q16_usaaao_2022': 'easy',
    'q17_usaaao_2022': 'easy',
    'q18_usaaao_2022': 'easy',
    'q19_usaaao_2022': 'easy',
    'q20_usaaao_2022': 'easy',
    'q21_usaaao_2022': 'easy',
    'q22_usaaao_2022': 'easy',
    'q23_usaaao_2022': 'easy',
    'q24_usaaao_2022': 'easy',
    'q25_usaaao_2022': 'easy',
    'q26_usaaao_2022': 'easy',
    'q27_usaaao_2022': 'easy',
    'q28_usaaao_2022': 'easy',
    'q29_usaaao_2022': 'easy',
    'q30_usaaao_2022': 'easy',
    'q17_18_usaaao_2022': 'easy',
    'q17-18_usaaao_2022': 'easy',
    'q21_22_usaaao_2022': 'medium',
    'q21-22_usaaao_2022': 'medium',
    'q24_25_usaaao_2022': 'easy',
    'q24-25_usaaao_2022': 'easy',

    // --- USAAAO 2021 (Q1 - Q30) ---
    'q1_usaaao_2021': 'easy',
    'q2_usaaao_2021': 'easy',
    'q3_usaaao_2021': 'easy',
    'q4_usaaao_2021': 'easy',
    'q5_usaaao_2021': 'easy',
    'q6_usaaao_2021': 'theory',
    'q7_usaaao_2021': 'easy',
    'q8_usaaao_2021': 'easy',
    'q9_usaaao_2021': 'easy',
    'q10_usaaao_2021': 'theory',
    'q11_usaaao_2021': 'theory',
    'q12_usaaao_2021': 'easy',
    'q13_usaaao_2021': 'easy',
    'q14_usaaao_2021': 'easy',
    'q15_usaaao_2021': 'easy',
    'q16_usaaao_2021': 'easy',
    'q17_usaaao_2021': 'theory',
    'q18_usaaao_2021': 'easy',
    'q19_usaaao_2021': 'easy',
    'q20_usaaao_2021': 'theory',
    'q21_usaaao_2021': 'easy',
    'q22_usaaao_2021': 'easy',
    'q23_usaaao_2021': 'easy',
    'q24_usaaao_2021': 'theory',
    'q25_usaaao_2021': 'easy',
    'q26_usaaao_2021': 'easy',
    'q27_usaaao_2021': 'easy',
    'q28_usaaao_2021': 'easy',
    'q29_usaaao_2021': 'easy',
    'q30_usaaao_2021': 'easy',

    // --- USAAAO 2020 (Q1 - Q30) ---
    'q1_usaaao_2020': 'easy',
    'q2_3_usaaao_2020': 'easy',
    'q2-3_usaaao_2020': 'easy',
    'q4_usaaao_2020': 'theory',
    'q5_usaaao_2020': 'easy',
    'q6_usaaao_2020': 'easy',
    'q7_usaaao_2020': 'easy',
    'q8_usaaao_2020': 'easy',
    'q9_usaaao_2020': 'theory',
    'q10_usaaao_2020': 'easy',
    'q11_usaaao_2020': 'theory',
    'q12_usaaao_2020': 'easy',
    'q13_usaaao_2020': 'easy',
    'q14_usaaao_2020': 'theory',
    'q15_usaaao_2020': 'theory',
    'q16_17_usaaao_2020': 'easy',
    'q16-17_usaaao_2020': 'easy',
    'q18_19_usaaao_2020': 'easy',
    'q18-19_usaaao_2020': 'easy',
    'q20_usaaao_2020': 'theory',
    'q21_usaaao_2020': 'theory',
    'q22_usaaao_2020': 'theory',
    'q23_24_usaaao_2020': 'easy',
    'q23-24_usaaao_2020': 'easy',
    'q25_usaaao_2020': 'easy',
    'q26_usaaao_2020': 'easy',
    'q27_usaaao_2020': 'easy',
    'q28_usaaao_2020': 'theory',
    'q29_usaaao_2020': 'theory',
    'q30_usaaao_2020': 'easy',

    // --- USAAAO 2019 (Q1 - Q30) ---
    'q1_usaaao_2019': 'theory',
    'q2_usaaao_2019': 'theory',
    'q3_4_usaaao_2019': 'easy',
    'q3-4_usaaao_2019': 'easy',
    'q5_usaaao_2019': 'easy',
    'q6_usaaao_2019': 'easy',
    'q7_usaaao_2019': 'easy',
    'q8_9_usaaao_2019': 'easy',
    'q8-9_usaaao_2019': 'easy',
    'q10_usaaao_2019': 'easy',
    'q11_usaaao_2019': 'easy',
    'q12_usaaao_2019': 'easy',
    'q13_usaaao_2019': 'easy',
    'q14_usaaao_2019': 'easy',
    'q15_usaaao_2019': 'theory',
    'q16_usaaao_2019': 'easy',
    'q17_usaaao_2019': 'easy',
    'q18_usaaao_2019': 'easy',
    'q19_usaaao_2019': 'easy',
    'q20_usaaao_2019': 'theory',
    'q21_usaaao_2019': 'theory',
    'q22_usaaao_2019': 'theory',
    'q23_usaaao_2019': 'theory',
    'q24_usaaao_2019': 'easy',
    'q25_usaaao_2019': 'easy',
    'q26_usaaao_2019': 'easy',
    'q27_usaaao_2019': 'easy',
    'q28_usaaao_2019': 'easy',
    'q29_usaaao_2019': 'easy',
    'q30_usaaao_2019': 'easy',

    // --- USAAAO 2018 (Q1 - Q30) ---
    'q1_usaaao_2018': 'easy',
    'q2_usaaao_2018': 'theory',
    'q3_usaaao_2018': 'easy',
    'q4_usaaao_2018': 'easy',
    'q5_usaaao_2018': 'easy',
    'q6_usaaao_2018': 'easy',
    'q7_usaaao_2018': 'easy',
    'q8_usaaao_2018': 'theory',
    'q9_usaaao_2018': 'theory',
    'q10_usaaao_2018': 'theory',
    'q11_usaaao_2018': 'theory',
    'q12_usaaao_2018': 'theory',
    'q13_usaaao_2018': 'easy',
    'q14_usaaao_2018': 'theory',
    'q15_usaaao_2018': 'theory',
    'q16_usaaao_2018': 'theory',
    'q17_usaaao_2018': 'theory',
    'q18_usaaao_2018': 'theory',
    'q19_usaaao_2018': 'theory',
    'q20_usaaao_2018': 'theory',
    'q21_usaaao_2018': 'easy',
    'q22_usaaao_2018': 'theory',
    'q23_usaaao_2018': 'theory',
    'q24_usaaao_2018': 'easy',
    'q25_usaaao_2018': 'theory',
    'q26_usaaao_2018': 'theory',
    'q27_usaaao_2018': 'theory',
    'q28_usaaao_2018': 'easy',
    'q29_usaaao_2018': 'theory',
    'q30_usaaao_2018': 'easy',

    // --- USAAAO 2017 (Q1 - Q31) ---
    'q1_usaaao_2017': 'easy',
    'q2_3_usaaao_2017': 'easy',
    'q2-3_usaaao_2017': 'easy',
    'q4_usaaao_2017': 'theory',
    'q5_usaaao_2017': 'easy',
    'q6_usaaao_2017': 'easy',
    'q7_8_usaaao_2017': 'easy',
    'q7-8_usaaao_2017': 'easy',
    'q9_usaaao_2017': 'easy',
    'q10_usaaao_2017': 'easy',
    'q11_usaaao_2017': 'easy',
    'q12_usaaao_2017': 'theory',
    'q13_usaaao_2017': 'theory',
    'q14_usaaao_2017': 'easy',
    'q15_usaaao_2017': 'theory',
    'q16_usaaao_2017': 'theory',
    'q17_usaaao_2017': 'theory',
    'q18_usaaao_2017': 'theory',
    'q19_22_usaaao_2017': 'medium',
    'q19-22_usaaao_2017': 'medium',
    'q23_usaaao_2017': 'theory',
    'q24_usaaao_2017': 'theory',
    'q25_usaaao_2017': 'easy',
    'q26_usaaao_2017': 'theory',
    'q27_usaaao_2017': 'easy',
    'q28_usaaao_2017': 'theory',
    'q29_usaaao_2017': 'theory',
    'q30_usaaao_2017': 'easy',
    'q31_usaaao_2017': 'theory',

    // --- USAAAO 2016 (Q1 - Q34) ---
    'q1_usaaao_2016': 'easy',
    'q2_usaaao_2016': 'easy',
    'q3_usaaao_2016': 'easy',
    'q4_usaaao_2016': 'easy',
    'q5_usaaao_2016': 'easy',
    'q6_usaaao_2016': 'easy',
    'q7_usaaao_2016': 'easy',
    'q8_usaaao_2016': 'easy',
    'q9_usaaao_2016': 'easy',
    'q10_usaaao_2016': 'easy',
    'q11_usaaao_2016': 'easy',
    'q12_usaaao_2016': 'theory',
    'q13_usaaao_2016': 'easy',
    'q14_usaaao_2016': 'theory',
    'q15_usaaao_2016': 'easy',
    'q16_usaaao_2016': 'easy',
    'q17_usaaao_2016': 'easy',
    'q18_usaaao_2016': 'easy',
    'q19_usaaao_2016': 'easy',
    'q20_usaaao_2016': 'theory',
    'q21_usaaao_2016': 'easy',
    'q22_usaaao_2016': 'easy',
    'q23_usaaao_2016': 'theory',
    'q24_usaaao_2016': 'theory',
    'q25_usaaao_2016': 'theory',
    'q26_usaaao_2016': 'theory',
    'q27_usaaao_2016': 'theory',
    'q28_usaaao_2016': 'theory',
    'q29_usaaao_2016': 'theory',
    'q30_31_usaaao_2016': 'theory',
    'q30-31_usaaao_2016': 'theory',
    'q32_usaaao_2016': 'theory',
    'q33_usaaao_2016': 'theory',
    'q34_usaaao_2016': 'theory',

    // --- USAAAO 2015 (Q1 - Q30) ---
    'q1_usaaao_2015': 'theory',
    'q2_usaaao_2015': 'theory',
    'q3_usaaao_2015': 'easy',
    'q4_usaaao_2015': 'easy',
    'q5_6_usaaao_2015': 'easy',
    'q5-6_usaaao_2015': 'easy',
    'q7_usaaao_2015': 'easy',
    'q8_usaaao_2015': 'theory',
    'q9_usaaao_2015': 'theory',
    'q10_usaaao_2015': 'easy',
    'q11_usaaao_2015': 'easy',
    'q12_usaaao_2015': 'theory',
    'q13_usaaao_2015': 'easy',
    'q14_usaaao_2015': 'theory',
    'q15_usaaao_2015': 'easy',
    'q16_usaaao_2015': 'easy',
    'q17_usaaao_2015': 'theory',
    'q18_usaaao_2015': 'easy',
    'q19_usaaao_2015': 'theory',
    'q20_usaaao_2015': 'easy',
    'q21_usaaao_2015': 'theory',
    'q22_usaaao_2015': 'easy',
    'q23_usaaao_2015': 'easy',
    'q24_usaaao_2015': 'easy',
    'q25_usaaao_2015': 'easy',
    'q26_usaaao_2015': 'easy',
    'q27_usaaao_2015': 'easy',
    'q28_usaaao_2015': 'easy',
    'q29_usaaao_2015': 'easy',
    'q30_usaaao_2015': 'easy',

    // --- USAAAO 2015 Practice (Q1 - Q20) ---
    'q1_usaaao_2015_practice': 'theory',
    'q2_usaaao_2015_practice': 'theory',
    'q3_usaaao_2015_practice': 'theory',
    'q4_usaaao_2015_practice': 'easy',
    'q5_usaaao_2015_practice': 'easy',
    'q6_usaaao_2015_practice': 'theory',
    'q7_usaaao_2015_practice': 'easy',
    'q8_usaaao_2015_practice': 'easy',
    'q9_usaaao_2015_practice': 'theory',
    'q10_usaaao_2015_practice': 'easy',
    'q11_usaaao_2015_practice': 'easy',
    'q12_usaaao_2015_practice': 'easy',
    'q13_usaaao_2015_practice': 'theory',
    'q14_usaaao_2015_practice': 'easy',
    'q15_usaaao_2015_practice': 'theory',
    'q16_usaaao_2015_practice': 'easy',
    'q17_usaaao_2015_practice': 'easy',
    'q18_usaaao_2015_practice': 'easy',
    'q19_usaaao_2015_practice': 'easy',
    'q20_usaaao_2015_practice': 'easy',

    // --- USAAAO NAO 2026 (P1 - P9) ---
    'p1_usaaao_nao_2026': 'medium',
    'p2_usaaao_nao_2026': 'medium',
    'p3_usaaao_nao_2026': 'medium',
    'p4_usaaao_nao_2026': 'medium',
    'p5_usaaao_nao_2026': 'medium',
    'p6_usaaao_nao_2026': 'hard',
    'p7_usaaao_nao_2026': 'hard',
    'p8_usaaao_nao_2026': 'hard',
    'p9_usaaao_nao_2026': 'hard',

    // --- USAAAO NAO 2025 (P1 - P7) ---
    'p1_usaaao_nao_2025': 'medium',
    'p2_usaaao_nao_2025': 'medium',
    'p3_usaaao_nao_2025': 'medium',
    'p4_usaaao_nao_2025': 'medium',
    'p5_usaaao_nao_2025': 'hard',
    'p6_usaaao_nao_2025': 'hard',
    'p7_usaaao_nao_2025': 'hard',

    // --- USAAAO NAO 2024 (P1 - P8) ---
    'p1_usaaao_nao_2024': 'medium',
    'p2_usaaao_nao_2024': 'medium',
    'p3_usaaao_nao_2024': 'hard',
    'p4_usaaao_nao_2024': 'medium',
    'p5_usaaao_nao_2024': 'hard',
    'p6_usaaao_nao_2024': 'hard',
    'p7_usaaao_nao_2024': 'hard',
    'p8_usaaao_nao_2024': 'hard',

    // --- USAAAO NAO 2023 (P1 - P9) ---
    'p1_usaaao_nao_2023': 'medium',
    'p2_usaaao_nao_2023': 'medium',
    'p3_usaaao_nao_2023': 'medium',
    'p4_usaaao_nao_2023': 'medium',
    'p5_usaaao_nao_2023': 'hard',
    'p6_usaaao_nao_2023': 'medium',
    'p7_usaaao_nao_2023': 'hard',
    'p8_usaaao_nao_2023': 'hard',
    'p9_usaaao_nao_2023': 'hard',

    // --- USAAAO NAO 2022 (P1 - P9) ---
    'p1_usaaao_nao_2022': 'medium',
    'p2_usaaao_nao_2022': 'medium',
    'p3_usaaao_nao_2022': 'medium',
    'p4_usaaao_nao_2022': 'medium',
    'p5_usaaao_nao_2022': 'medium',
    'p6_usaaao_nao_2022': 'medium',
    'p7_usaaao_nao_2022': 'hard',
    'p8_usaaao_nao_2022': 'hard',
    'p9_usaaao_nao_2022': 'hard',

    // --- USAAAO NAO 2021 (P1 - P10) ---
    'p1_usaaao_nao_2021': 'medium',
    'p2_usaaao_nao_2021': 'medium',
    'p3_usaaao_nao_2021': 'medium',
    'p4_usaaao_nao_2021': 'medium',
    'p5_usaaao_nao_2021': 'medium',
    'p6_usaaao_nao_2021': 'medium',
    'p7_usaaao_nao_2021': 'hard',
    'p8_usaaao_nao_2021': 'hard',
    'p9_usaaao_nao_2021': 'hard',
    'p10_usaaao_nao_2021': 'hard',

    // --- USAAAO NAO 2020 (P1 - P12) ---
    'p1_usaaao_nao_2020': 'medium',
    'p2_usaaao_nao_2020': 'medium',
    'p3_usaaao_nao_2020': 'medium',
    'p4_usaaao_nao_2020': 'medium',
    'p5_usaaao_nao_2020': 'medium',
    'p6_usaaao_nao_2020': 'medium',
    'p7_usaaao_nao_2020': 'hard',
    'p8_usaaao_nao_2020': 'hard',
    'p9_usaaao_nao_2020': 'hard',
    'p10_usaaao_nao_2020': 'medium',
    'p11_usaaao_nao_2020': 'hard',
    'p12_usaaao_nao_2020': 'hard',

    // --- USAAAO NAO 2019 (P1 - P11) ---
    'p1_usaaao_nao_2019': 'medium',
    'p2_usaaao_nao_2019': 'medium',
    'p3_usaaao_nao_2019': 'medium',
    'p4_usaaao_nao_2019': 'medium',
    'p5_usaaao_nao_2019': 'hard',
    'p6_usaaao_nao_2019': 'medium',
    'p7_usaaao_nao_2019': 'hard',
    'p8_usaaao_nao_2019': 'hard',
    'p9_usaaao_nao_2019': 'hard',
    'p10_usaaao_nao_2019': 'hard',
    'p11_usaaao_nao_2019': 'hard',

    // --- USAAAO NAO 2018 (P1 - P14) ---
    'p1_usaaao_nao_2018': 'medium',
    'p2_usaaao_nao_2018': 'easy',
    'p3_usaaao_nao_2018': 'easy',
    'p4_usaaao_nao_2018': 'easy',
    'p5_usaaao_nao_2018': 'easy',
    'p6_usaaao_nao_2018': 'easy',
    'p7_usaaao_nao_2018': 'easy',
    'p8_usaaao_nao_2018': 'medium',
    'p9_usaaao_nao_2018': 'medium',
    'p10_usaaao_nao_2018': 'easy',
    'p11_usaaao_nao_2018': 'medium',
    'p12_usaaao_nao_2018': 'hard',
    'p13_usaaao_nao_2018': 'medium',
    'p14_usaaao_nao_2018': 'hard',

    // --- USAAAO NAO 2017 (P1 - P9) ---
    'p1_usaaao_nao_2017': 'medium',
    'p2_usaaao_nao_2017': 'medium',
    'p3_usaaao_nao_2017': 'medium',
    'p4_usaaao_nao_2017': 'medium',
    'p5_usaaao_nao_2017': 'medium',
    'p6_usaaao_nao_2017': 'medium',
    'p7_usaaao_nao_2017': 'hard',
    'p8_usaaao_nao_2017': 'hard',
    'p9_usaaao_nao_2017': 'hard',

    // --- USAAAO NAO 2016 (P1 - P14) ---
    'p1_usaaao_nao_2016': 'medium',
    'p2_usaaao_nao_2016': 'medium',
    'p3_usaaao_nao_2016': 'medium',
    'p4_usaaao_nao_2016': 'medium',
    'p5_usaaao_nao_2016': 'hard',
    'p6_usaaao_nao_2016': 'hard',
    'p7_usaaao_nao_2016': 'medium',
    'p8_usaaao_nao_2016': 'medium',
    'p9_usaaao_nao_2016': 'hard',
    'p10_usaaao_nao_2016': 'medium',
    'p11_usaaao_nao_2016': 'medium',
    'p12_usaaao_nao_2016': 'medium',
    'p13_usaaao_nao_2016': 'hard',
    'p14_usaaao_nao_2016': 'hard',

    // --- USAAAO NAO 2015 (P1 - P14) ---
    'p1_usaaao_nao_2015': 'easy',
    'p2_usaaao_nao_2015': 'medium',
    'p3_usaaao_nao_2015': 'easy',
    'p4_usaaao_nao_2015': 'medium',
    'p5_usaaao_nao_2015': 'medium',
    'p6_usaaao_nao_2015': 'medium',
    'p7_usaaao_nao_2015': 'easy',
    'p8_usaaao_nao_2015': 'medium',
    'p9_usaaao_nao_2015': 'easy',
    'p10_usaaao_nao_2015': 'hard',
    'p11_usaaao_nao_2015': 'hard',
    'p12_usaaao_nao_2015': 'medium',
    'p13_usaaao_nao_2015': 'hard',
    'p14_usaaao_nao_2015': 'hard',

    // --- USAAAO NAO 2014 (P1 - P19) ---
    'p1_usaaao_nao_2014': 'easy',
    'p2_usaaao_nao_2014': 'easy',
    'p3_usaaao_nao_2014': 'easy',
    'p4_usaaao_nao_2014': 'easy',
    'p5_usaaao_nao_2014': 'easy',
    'p6_usaaao_nao_2014': 'easy',
    'p7_usaaao_nao_2014': 'easy',
    'p8_usaaao_nao_2014': 'easy',
    'p9_usaaao_nao_2014': 'easy',
    'p10_usaaao_nao_2014': 'easy',
    'p11_usaaao_nao_2014': 'easy',
    'p12_usaaao_nao_2014': 'easy',
    'p13_usaaao_nao_2014': 'easy',
    'p14_usaaao_nao_2014': 'easy',
    'p15_usaaao_nao_2014': 'medium',
    'p16_usaaao_nao_2014': 'medium',
    'p17_usaaao_nao_2014': 'medium',
    'p18_usaaao_nao_2014': 'medium',
    'p19_usaaao_nao_2014': 'medium'
};

export const RANKS = [
    { id: 'rank-0', name: "Novice Observer", req: 0 },
    { id: 'rank-5', name: "Cadet", req: 5 },
    { id: 'rank-10', name: "Explorer", req: 10 },
    { id: 'rank-25', name: "Specialist", req: 25 },
    { id: 'rank-50', name: "Expert", req: 50 },
    { id: 'rank-67', name: "Stellar Anomaly", req: 67 },
    { id: 'rank-75', name: "Master", req: 75 },
    { id: 'rank-100', name: "Grandmaster", req: 100 },
    { id: 'rank-125', name: "Cosmic Voyager", req: 125 },
    { id: 'rank-150', name: "Galaxy Weaver", req: 150 },
    { id: 'rank-175', name: "Quasar Tamer", req: 175 },
    { id: 'rank-200', name: "Universal Architect", req: 200 },
    { id: 'rank-250', name: "Astral Deity", req: 250 }
];

export function getUserAvatarUrl(user) {
    if (!user) return `https://ui-avatars.com/api/?name=Guest&background=1C1D22&color=FFFFFF`;
    const localCustomAvatar = localStorage.getItem(`supernova_avatar_${user.uid}`);
    if (localCustomAvatar) return localCustomAvatar;
    if (user.photoURL) return user.photoURL;
    const displayName = user.displayName || user.email.split('@')[0];
    return `https://ui-avatars.com/api/?name=${encodeURIComponent(displayName)}&background=35E6FF&color=050507&bold=true`;
}

export function getRankForCount(count) {
    let currentRank = RANKS[0];
    for (const r of RANKS) {
        if (count >= r.req) currentRank = r;
    }
    return currentRank.name;
}

function syncAuthHeaderAndProfile() {
    const loginBtn = document.getElementById('loginBtn');
    const logoutBtn = document.getElementById('logoutBtn');
    const sidebarLogout = document.getElementById('btn-logout');
    const profileLink = document.getElementById('profileLink');

    const headerName = document.getElementById('user-name-display');
    const headerRole = document.getElementById('user-role-display');
    const headerAvatar = document.getElementById('user-avatar');

    if (profileLink) profileLink.style.display = 'flex';

    userProgress = getSolvedEntries();

    if (currentUser) {
        if (loginBtn) loginBtn.style.display = 'none';
        if (logoutBtn) logoutBtn.style.display = 'inline-flex';

        const displayName = currentUser.displayName || (currentUser.email ? currentUser.email.split('@')[0] : 'Student');
        const avatarUrl = getUserAvatarUrl(currentUser);
        const rankTitle = getRankForCount(getTotalSolvedCount());

        if (headerName) headerName.innerText = displayName;
        if (headerRole) headerRole.innerText = rankTitle;
        if (headerAvatar) headerAvatar.src = avatarUrl;

        updateProfileUI(currentUser);
        updateProblemButtons();
        updateCooldownBadges(currentUser.uid);

        if (document.getElementById('activityChart')) {
            const activeBtn = document.querySelector('.filter-btn.active');
            const currentMode = activeBtn ? activeBtn.id.replace('btn-', '') : 'week';
            updateChart(currentMode);
            renderActivityLog();
        }

        if (sidebarLogout) {
            const labelSpan = sidebarLogout.querySelector('.nav-label');
            const iconEl = sidebarLogout.querySelector('i');
            if (iconEl) iconEl.className = 'fa-solid fa-arrow-right-from-bracket';
            if (labelSpan) {
                labelSpan.textContent = 'Logout';
            } else {
                sidebarLogout.innerHTML = '<i class="fa-solid fa-arrow-right-from-bracket" aria-hidden="true"></i> Logout';
            }
            sidebarLogout.title = 'Logout';
            sidebarLogout.onclick = (e) => {
                e.preventDefault();
                const inSubfolder = /\/(practice|handouts)\//i.test(window.location.pathname);
                signOut(auth).then(() => {
                    window.location.href = inSubfolder ? '../index.html' : 'index.html';
                });
            };
        }
    } else {
        if (loginBtn) loginBtn.style.display = 'inline-flex';
        if (logoutBtn) logoutBtn.style.display = 'none';

        const sampleCount = getGuestSampleCount();
        if (headerName) headerName.innerText = "Guest";
        if (headerRole) headerRole.innerText = `Guest Preview (${sampleCount}/${GUEST_SAMPLE_LIMIT})`;
        if (headerAvatar) headerAvatar.src = getUserAvatarUrl(null);

        if (document.getElementById('activityChart')) {
            updateChart('week');
            renderActivityLog();
        }

        if (sidebarLogout) {
            const labelSpan = sidebarLogout.querySelector('.nav-label');
            const iconEl = sidebarLogout.querySelector('i');
            if (iconEl) iconEl.className = 'fa-solid fa-right-to-bracket';
            if (labelSpan) {
                labelSpan.textContent = 'Sign In';
            } else {
                sidebarLogout.innerHTML = '<i class="fa-solid fa-right-to-bracket" aria-hidden="true"></i> Sign In';
            }
            sidebarLogout.title = 'Sign In or Create Account';
            sidebarLogout.onclick = (e) => {
                e.preventDefault();
                openAuthModal({
                    mode: 'login',
                    title: 'Sign In to Supernova Guide',
                    reason: 'Sign in to sync your solved problems, streaks, and Mistake Notebook across laptop and phone.'
                });
            };
        }
    }
}

subscribeProgress(() => {
    syncAuthHeaderAndProfile();
});

onAuthStateChanged(auth, (user) => {
    if (user) {
        currentUser = user;
        initUserProgressSync(user);
    } else {
        currentUser = null;
        clearSessionProgress();
    }
    syncAuthHeaderAndProfile();
});

window.toggleProblemSolved = async function(problemId) {
    if (!currentUser) {
        triggerGuestLimitModal({ context: 'progress' });
        return;
    }
    const btn = document.getElementById(`btn-${problemId}`);
    const res = await markProblemSolved(problemId);

    if (res.alreadySolved) {
        showToast("Problem already marked as solved.");
    } else if (res.ok) {
        if (btn) {
            btn.innerHTML = '<i class="fas fa-check-circle"></i> Solved!';
            btn.classList.add('solved');
        }
        triggerConfetti();
        showToast("Problem solved! Synced to cloud.");
    }
};

function updateProblemButtons() {
    userProgress.forEach(item => {
        const altId = item.id.replace('-', '_');
        const btn = document.getElementById(`btn-${item.id}`) || document.getElementById(`btn-${altId}`);
        if (btn) {
            btn.innerHTML = '<i class="fas fa-check-circle"></i> Solved!';
            btn.classList.add('solved');
        }
    });
}

function getRemainingCooldown(key) {
    const lastTs = parseInt(localStorage.getItem(key) || '0', 10);
    if (!lastTs) return 0;
    const elapsed = Date.now() - lastTs;
    return elapsed < COOLDOWN_MS ? (COOLDOWN_MS - elapsed) : 0;
}

function formatCooldown(ms) {
    const days = Math.floor(ms / (1000 * 60 * 60 * 24));
    const hours = Math.ceil((ms % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    return `${days}d ${hours}h`;
}

function updateCooldownBadges(uid) {
    const nameBadge = document.getElementById('name-cooldown-status');
    const avatarBadge = document.getElementById('avatar-cooldown-status');

    const nameRem = getRemainingCooldown(`supernova_last_name_change_${uid}`);
    const avatarRem = getRemainingCooldown(`supernova_last_avatar_change_${uid}`);

    if (nameBadge) {
        nameBadge.innerHTML = nameRem > 0
            ? `<i class="fa-solid fa-lock"></i> Name locked for ${formatCooldown(nameRem)}`
            : `<i class="fa-solid fa-unlock"></i> Name change available (14d limit)`;
        nameBadge.style.color = nameRem > 0 ? 'var(--accent-rose)' : 'var(--accent-green)';
    }

    if (avatarBadge) {
        avatarBadge.innerHTML = avatarRem > 0
            ? `<i class="fa-solid fa-lock"></i> Avatar locked for ${formatCooldown(avatarRem)}`
            : `<i class="fa-solid fa-unlock"></i> Avatar change available (14d limit)`;
        avatarBadge.style.color = avatarRem > 0 ? 'var(--accent-rose)' : 'var(--accent-green)';
    }
}

window.enableEditUsername = () => {
    if (!currentUser) { window.openAuthModal(); return; }
    const rem = getRemainingCooldown(`supernova_last_name_change_${currentUser.uid}`);
    if (rem > 0) {
        showToast(`Callsign can only be changed once every 14 days. Remaining: ${formatCooldown(rem)}`);
        return;
    }
    const viewEl = document.getElementById('viewMode');
    const editEl = document.getElementById('editUserContainer');
    if (viewEl) viewEl.style.display = 'none';
    if (editEl) editEl.style.display = 'flex';
};

window.cancelEditUsername = () => {
    const viewEl = document.getElementById('viewMode');
    const editEl = document.getElementById('editUserContainer');
    if (viewEl) viewEl.style.display = 'block';
    if (editEl) editEl.style.display = 'none';
};

window.saveNewUsername = () => {
    if (!currentUser) { window.openAuthModal(); return; }
    const rem = getRemainingCooldown(`supernova_last_name_change_${currentUser.uid}`);
    if (rem > 0) {
        showToast(`Cooldown active: ${formatCooldown(rem)} remaining.`);
        return;
    }
    const newName = document.getElementById('newUsernameInput').value.trim();
    if (newName.length < 3) {
        showToast("Callsign must be at least 3 characters.");
        return;
    }
    updateProfile(currentUser, { displayName: newName }).then(() => {
        localStorage.setItem(`supernova_last_name_change_${currentUser.uid}`, Date.now().toString());
        window.location.reload();
    });
};

window.triggerAvatarUpload = () => {
    if (!currentUser) { window.openAuthModal(); return; }
    const rem = getRemainingCooldown(`supernova_last_avatar_change_${currentUser.uid}`);
    if (rem > 0) {
        showToast(`Profile picture can only be changed once every 14 days. Remaining: ${formatCooldown(rem)}`);
        return;
    }
    const fileInput = document.getElementById('avatarFileInput');
    if (fileInput) fileInput.click();
};

document.addEventListener('change', (e) => {
    if (e.target && e.target.id === 'avatarFileInput') {
        const file = e.target.files[0];
        if (!file || !currentUser) return;

        const rem = getRemainingCooldown(`supernova_last_avatar_change_${currentUser.uid}`);
        if (rem > 0) {
            showToast(`Cooldown active: ${formatCooldown(rem)} remaining.`);
            return;
        }

        const reader = new FileReader();
        reader.onload = (ev) => {
            const img = new Image();
            img.onload = () => {
                const canvas = document.createElement('canvas');
                canvas.width = 180;
                canvas.height = 180;
                const ctx = canvas.getContext('2d');
                const minDim = Math.min(img.width, img.height);
                const sx = (img.width - minDim) / 2;
                const sy = (img.height - minDim) / 2;
                ctx.drawImage(img, sx, sy, minDim, minDim, 0, 0, 180, 180);

                const dataUrl = canvas.toDataURL('image/jpeg', 0.85);
                localStorage.setItem(`supernova_avatar_${currentUser.uid}`, dataUrl);
                localStorage.setItem(`supernova_last_avatar_change_${currentUser.uid}`, Date.now().toString());
                window.location.reload();
            };
            img.src = ev.target.result;
        };
        reader.readAsDataURL(file);
    }
});

function updateProfileUI(user) {
    const nameDisplay = document.getElementById('profileUsername');
    const emailDisplay = document.getElementById('profileEmail');
    const profileAvatarImg = document.getElementById('profileAvatarImg');
    const statsCount = document.getElementById('statsCount');
    const statsRank = document.getElementById('statsRank');
    const progressBar = document.getElementById('levelProgress');
    const progressPercent = document.getElementById('progressPercent');
    const statsStreak = document.getElementById('statsStreak');

    if (nameDisplay) nameDisplay.innerText = user.displayName || (user.email ? user.email.split('@')[0] : 'Student');
    if (emailDisplay) emailDisplay.innerText = user.email || '';
    if (profileAvatarImg) profileAvatarImg.src = getUserAvatarUrl(user);

    if (statsStreak) {
        const streakData = getStreakData();
        statsStreak.innerText = String(streakData.current || 0);
    }

    if (statsCount) {
        const count = getTotalSolvedCount();
        statsCount.innerText = count;

        let currentRank = RANKS[0];
        let nextRank = RANKS[1];
        let maxUnlockedIndex = 0;

        RANKS.forEach((r, index) => {
            const el = document.getElementById(r.id);
            if (el) {
                el.classList.remove('active', 'unlocked');
                if (count >= r.req) {
                    el.classList.add('unlocked');
                    currentRank = r;
                    nextRank = RANKS[index + 1] || r;
                    maxUnlockedIndex = index;
                }
            }
        });

        const activeEl = document.getElementById(RANKS[maxUnlockedIndex].id);
        if (activeEl) {
            activeEl.classList.remove('unlocked');
            activeEl.classList.add('active');
        }

        let progress = count >= RANKS[RANKS.length - 1].req
            ? 100
            : ((count - currentRank.req) / (nextRank.req - currentRank.req)) * 100;

        if (statsRank) statsRank.innerText = currentRank.name;
        if (progressBar) progressBar.style.width = Math.max(4, Math.min(progress, 100)) + "%";
        if (progressPercent) progressPercent.innerText = Math.round(progress) + "%";

        let counts = { easy: 0, medium: 0, hard: 0, theory: 0 };
        userProgress.forEach(p => {
            let diff = difficultyMap[p.id];
            if (diff && counts[diff] !== undefined) counts[diff]++;
        });

        if (document.getElementById('stat-easy')) {
            document.getElementById('stat-easy').innerText = counts.easy;
            document.getElementById('stat-medium').innerText = counts.medium;
            document.getElementById('stat-hard').innerText = counts.hard;
            document.getElementById('stat-theory').innerText = counts.theory;
        }
    }
}

window.updateChart = (timeframe) => {
    const ctx = document.getElementById('activityChart');
    if (!ctx || typeof Chart === 'undefined') return;

    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    const clickedBtn = document.getElementById(`btn-${timeframe}`);
    if (clickedBtn) clickedBtn.classList.add('active');

    const now = new Date();
    let limitDate = new Date();
    if (timeframe === 'week') limitDate.setDate(now.getDate() - 6);
    else if (timeframe === 'month') limitDate.setDate(now.getDate() - 29);
    else if (timeframe === 'all') {
        if (userProgress.length > 0) {
            const allDates = userProgress.map(p => new Date(p.date).getTime());
            limitDate = new Date(Math.min(...allDates));
            limitDate.setDate(limitDate.getDate() - 1);
        } else {
            limitDate.setMonth(now.getMonth() - 1);
        }
    }

    const filteredData = userProgress.filter(item => new Date(item.date) >= limitDate);
    const grouped = {};
    filteredData.forEach(item => {
        const dateObj = new Date(item.date);
        const key = dateObj.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        grouped[key] = (grouped[key] || 0) + 1;
    });

    let labels = Object.keys(grouped);
    let dataPoints = Object.values(grouped);
    if (labels.length === 0) { labels = ["No Activity Yet"]; dataPoints = [0]; }

    if (progressChart) progressChart.destroy();
    progressChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Solved Problems',
                data: dataPoints,
                borderColor: '#35E6FF',
                backgroundColor: 'rgba(53, 230, 255, 0.15)',
                borderWidth: 2.5,
                tension: 0.35,
                pointBackgroundColor: '#0A0A0C',
                pointBorderColor: '#35E6FF',
                pointBorderWidth: 2,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: 'rgba(255,255,255,0.06)' }, ticks: { stepSize: 1, color: '#8A94A6' } },
                x: { grid: { display: false }, ticks: { color: '#8A94A6' } }
            }
        }
    });
};

function renderActivityLog() {
    const listContainer = document.getElementById('activityLogList');
    if (!listContainer) return;

    listContainer.innerHTML = '';
    const sorted = [...userProgress].sort((a, b) => new Date(b.date) - new Date(a.date));

    if (sorted.length === 0) {
        listContainer.innerHTML = '<div style="color:var(--text-muted); font-style:italic; text-align:center; padding:20px;">No problems solved yet. Visit Study &amp; Practice to begin!</div>';
        return;
    }

    sorted.forEach(item => {
        const dateObj = new Date(item.date);
        const dateStr = dateObj.toLocaleDateString('en-US', { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' });
        const displayId = item.id.toUpperCase().replace(/_/g, ' ');

        const row = document.createElement('div');
        row.className = 'activity-item';
        row.innerHTML = `
            <div class="activity-icon"><i class="fas fa-check"></i></div>
            <div class="activity-info">
                <span class="activity-id">Solved: <strong style="color:var(--text-pure);">${displayId}</strong></span>
                <span class="activity-date">${dateStr}</span>
            </div>
        `;
        listContainer.appendChild(row);
    });
}

// --- UNIVERSAL AUTH MODAL & SHARED GUEST PREVIEW UI ---
let isLoginMode = true;
let authModalWired = false;

function ensureSharedAuthAndGuestStyles() {
    if (document.getElementById('sn-auth-guest-styles')) return;
    const style = document.createElement('style');
    style.id = 'sn-auth-guest-styles';
    style.textContent = `
        /* Universal Sign-In / Sign-Up Modal */
        .sn-auth-modal {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 9800;
            background: rgba(5, 6, 10, 0.84);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            align-items: center;
            justify-content: center;
            padding: 18px;
        }
        .sn-auth-modal.open {
            display: flex;
        }
        .sn-auth-dialog {
            background: #15161A;
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 16px;
            width: 100%;
            max-width: 410px;
            padding: 28px 26px 24px;
            position: relative;
            box-shadow: 0 24px 64px rgba(0, 0, 0, 0.65);
            color: #EDEDED;
            font-family: 'Inter', -apple-system, sans-serif;
            text-align: left;
        }
        .sn-auth-close {
            position: absolute;
            top: 14px;
            right: 14px;
            width: 32px;
            height: 32px;
            border-radius: 8px;
            background: #101115;
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: #8A94A6;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            transition: color 0.15s, border-color 0.15s;
        }
        .sn-auth-close:hover {
            color: #FFFFFF;
            border-color: rgba(255, 255, 255, 0.25);
        }
        .sn-auth-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-family: 'Space Mono', monospace;
            font-size: 0.68rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #35E6FF;
            background: rgba(53, 230, 255, 0.1);
            border: 1px solid rgba(53, 230, 255, 0.25);
            padding: 4px 10px;
            border-radius: 99px;
            margin-bottom: 12px;
        }
        .sn-auth-title {
            font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
            font-size: 1.45rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 0 6px;
            padding-right: 28px;
        }
        .sn-auth-reason {
            font-size: 0.85rem;
            line-height: 1.55;
            color: #B4BDCE;
            background: #101115;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-left: 3px solid #35E6FF;
            border-radius: 8px;
            padding: 10px 12px;
            margin: 0 0 16px;
        }
        .sn-auth-tabs {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px;
            background: #101115;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 10px;
            padding: 4px;
            margin-bottom: 16px;
        }
        .sn-auth-tab {
            background: transparent;
            border: none;
            color: #8A94A6;
            font-family: 'Inter', sans-serif;
            font-size: 0.82rem;
            font-weight: 600;
            padding: 8px 10px;
            border-radius: 7px;
            cursor: pointer;
            transition: background 0.15s, color 0.15s;
        }
        .sn-auth-tab.active {
            background: #1C1D22;
            color: #FFFFFF;
            box-shadow: inset 0 0 0 1px rgba(53, 230, 255, 0.25);
        }
        .sn-auth-field {
            margin-bottom: 12px;
        }
        .sn-auth-label {
            display: block;
            font-family: 'Space Mono', monospace;
            font-size: 0.68rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #8A94A6;
            margin-bottom: 6px;
        }
        .sn-auth-input-wrap {
            position: relative;
            display: flex;
            align-items: center;
        }
        .sn-auth-input {
            width: 100%;
            background: #101115;
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: #FFFFFF;
            border-radius: 8px;
            padding: 10px 12px;
            font-family: 'Inter', sans-serif;
            font-size: 0.88rem;
            outline: none;
            transition: border-color 0.15s;
        }
        .sn-auth-input:focus {
            border-color: #35E6FF;
        }
        .sn-auth-eye {
            position: absolute;
            right: 8px;
            background: none;
            border: none;
            color: #8A94A6;
            cursor: pointer;
            padding: 6px;
            font-size: 0.85rem;
        }
        .sn-auth-eye:hover {
            color: #35E6FF;
        }
        .sn-auth-forgot-row {
            display: flex;
            justify-content: flex-end;
            margin: -4px 0 14px;
        }
        .sn-auth-link-btn {
            background: none;
            border: none;
            color: #8A94A6;
            font-size: 0.78rem;
            cursor: pointer;
            padding: 0;
            text-decoration: underline;
        }
        .sn-auth-link-btn:hover {
            color: #35E6FF;
        }
        .sn-auth-submit {
            width: 100%;
            background: #35E6FF;
            color: #0A0A0C;
            border: none;
            border-radius: 8px;
            padding: 11px 16px;
            font-family: 'Inter', sans-serif;
            font-size: 0.9rem;
            font-weight: 700;
            cursor: pointer;
            transition: opacity 0.15s, transform 0.15s;
        }
        .sn-auth-submit:hover {
            opacity: 0.92;
        }
        .sn-auth-submit:disabled {
            opacity: 0.55;
            cursor: wait;
        }
        .sn-auth-error {
            color: #FFC1CC;
            font-size: 0.8rem;
            margin: 10px 0 0;
            min-height: 0;
        }
        .sn-auth-success {
            color: #2BE38A;
            font-size: 0.8rem;
            margin: 10px 0 0;
        }
        .sn-auth-footnote {
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px solid rgba(255, 255, 255, 0.08);
            font-family: 'Space Mono', monospace;
            font-size: 0.68rem;
            color: #8A94A6;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .sn-auth-footnote i {
            color: #2BE38A;
        }

        /* Guest Preview Banner & Anti-Abuse Lock Cards */
        .sn-guest-bar {
            background: #15161A;
            border: 1px solid rgba(53, 230, 255, 0.24);
            border-left: 3px solid #35E6FF;
            border-radius: 14px;
            padding: 14px 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            width: 100%;
        }
        .sn-guest-bar.limit-reached {
            border-color: rgba(255, 207, 92, 0.35);
            border-left-color: #FFCF5C;
        }
        .sn-guest-left {
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px 14px;
            min-width: 0;
        }
        .sn-guest-counter {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            font-family: 'Space Mono', monospace;
            font-size: 0.74rem;
            font-weight: 700;
            color: #0A0A0C;
            background: #35E6FF;
            padding: 5px 11px;
            border-radius: 99px;
            white-space: nowrap;
        }
        .sn-guest-bar.limit-reached .sn-guest-counter {
            background: #FFCF5C;
        }
        .sn-guest-copy {
            font-size: 0.84rem;
            color: #EDEDED;
            line-height: 1.45;
        }
        .sn-guest-copy span {
            color: #8A94A6;
        }
        .sn-guest-samples {
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }
        .sn-guest-sample-chip {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 5px 10px;
            border-radius: 8px;
            background: #101115;
            border: 1px solid rgba(255, 255, 255, 0.12);
            color: #EDEDED;
            font-family: 'Space Mono', monospace;
            font-size: 0.71rem;
            text-decoration: none;
            transition: border-color 0.15s, color 0.15s;
        }
        .sn-guest-sample-chip:hover {
            border-color: #35E6FF;
            color: #35E6FF;
        }
        .sn-guest-sample-chip.viewed {
            border-color: rgba(43, 227, 138, 0.35);
            color: #2BE38A;
        }
        .sn-guest-sample-chip.current {
            border-color: #35E6FF;
            background: rgba(53, 230, 255, 0.1);
            color: #FFFFFF;
        }
        .sn-guest-cta {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: #35E6FF;
            color: #0A0A0C;
            border: none;
            border-radius: 8px;
            padding: 8px 14px;
            font-family: 'Space Mono', monospace;
            font-size: 0.75rem;
            font-weight: 700;
            cursor: pointer;
            white-space: nowrap;
            transition: opacity 0.15s;
        }
        .sn-guest-cta:hover {
            opacity: 0.9;
        }
        .sn-guest-badge {
            font-family: 'Space Mono', monospace;
            font-size: 0.7rem;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 6px;
            background: rgba(43, 227, 138, 0.12);
            color: #2BE38A;
            border: 1px solid rgba(43, 227, 138, 0.3);
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }
        .sn-locked-badge {
            font-family: 'Space Mono', monospace;
            font-size: 0.7rem;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 6px;
            background: rgba(255, 193, 204, 0.1);
            color: #FFC1CC;
            border: 1px solid rgba(255, 193, 204, 0.25);
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }
        .sn-guest-solution-lock,
        .sn-guest-card-lock {
            background: #101115;
            border: 1px dashed rgba(255, 255, 255, 0.16);
            border-radius: 12px;
            padding: 18px 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 14px;
            margin-top: 12px;
        }
        .sn-guest-lock-text {
            display: flex;
            flex-direction: column;
            gap: 4px;
            min-width: 200px;
            flex: 1;
        }
        .sn-guest-lock-text strong {
            font-family: 'Bricolage Grotesque', -apple-system, sans-serif;
            font-size: 0.96rem;
            color: #FFFFFF;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .sn-guest-lock-text strong i {
            color: #35E6FF;
        }
        .sn-guest-lock-text span {
            font-size: 0.82rem;
            color: #8A94A6;
            line-height: 1.45;
        }
        .sn-guest-lock-btn {
            background: rgba(53, 230, 255, 0.12);
            color: #35E6FF;
            border: 1px solid rgba(53, 230, 255, 0.35);
            border-radius: 8px;
            padding: 9px 15px;
            font-family: 'Space Mono', monospace;
            font-size: 0.76rem;
            font-weight: 700;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 7px;
            transition: background 0.15s, color 0.15s;
        }
        .sn-guest-lock-btn:hover {
            background: #35E6FF;
            color: #0A0A0C;
        }
        .problem-card.sn-problem-locked {
            border-color: rgba(255, 255, 255, 0.06);
            background: rgba(21, 22, 26, 0.72);
        }
        @media (max-width: 800px) {
            .sn-guest-bar {
                padding: 12px 14px;
            }
            .sn-guest-cta,
            .sn-guest-lock-btn {
                width: 100%;
                justify-content: center;
            }
            .sn-auth-dialog {
                padding: 22px 18px 18px;
            }
        }
    `;
    document.head.appendChild(style);
}

function getInjectedOrExistingModal() {
    ensureSharedAuthAndGuestStyles();

    // If on index.html which ships #login-modal, don't duplicate
    if (document.getElementById('login-modal')) {
        return null;
    }

    let modal = document.getElementById('authModal');
    if (!modal && document.body) {
        modal = document.createElement('div');
        modal.id = 'authModal';
        modal.className = 'sn-auth-modal';
        modal.setAttribute('role', 'dialog');
        modal.setAttribute('aria-modal', 'true');
        modal.setAttribute('aria-labelledby', 'modalTitle');
        modal.innerHTML = `
            <div class="sn-auth-dialog">
                <button type="button" id="snAuthCloseBtn" class="sn-auth-close" aria-label="Close sign-in dialog">
                    <i class="fa-solid fa-xmark"></i>
                </button>
                <div class="sn-auth-eyebrow">
                    <i class="fa-solid fa-satellite-dish"></i> Supernova Account
                </div>
                <h3 id="modalTitle" class="sn-auth-title">Sign In to Supernova Guide</h3>
                <p id="authReasonBanner" class="sn-auth-reason" style="display:none;"></p>
                <div class="sn-auth-tabs" role="tablist">
                    <button type="button" id="snTabLogin" class="sn-auth-tab active" role="tab">Sign In</button>
                    <button type="button" id="snTabSignup" class="sn-auth-tab" role="tab">Create Account</button>
                </div>
                <form id="authForm">
                    <div id="snUsernameWrap" class="sn-auth-field" style="display:none;">
                        <label class="sn-auth-label" for="usernameInput">Callsign / Name</label>
                        <input type="text" id="usernameInput" class="sn-auth-input" placeholder="e.g. AstroExplorer" autocomplete="nickname">
                    </div>
                    <div class="sn-auth-field">
                        <label class="sn-auth-label" for="emailInput">Email Address</label>
                        <input type="email" id="emailInput" class="sn-auth-input" placeholder="student@supernova.edu" required autocomplete="email">
                    </div>
                    <div class="sn-auth-field">
                        <label class="sn-auth-label" for="passwordInput">Password</label>
                        <div class="sn-auth-input-wrap">
                            <input type="password" id="passwordInput" class="sn-auth-input" placeholder="••••••••" required autocomplete="current-password" style="padding-right:38px;">
                            <button type="button" id="snTogglePassBtn" class="sn-auth-eye" aria-label="Show or hide password">
                                <i class="fa-solid fa-eye"></i>
                            </button>
                        </div>
                    </div>
                    <div id="snForgotRow" class="sn-auth-forgot-row">
                        <button type="button" id="snResetPassBtn" class="sn-auth-link-btn">Forgot password? Reset it</button>
                    </div>
                    <button type="submit" id="submitAuthBtn" class="sn-auth-submit">Sign In &amp; Continue</button>
                    <p id="authError" class="sn-auth-error"></p>
                    <p id="authSuccess" class="sn-auth-success" style="display:none;"></p>
                </form>
                <div class="sn-auth-footnote">
                    <i class="fa-solid fa-cloud-arrow-up"></i>
                    <span>Stays on this page &amp; syncs progress across laptop and phone.</span>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }

    wireAuthModalEvents(modal);
    return modal;
}

function setAuthModalMode(mode) {
    isLoginMode = mode !== 'signup';
    const modalTitle = document.getElementById('modalTitle');
    const subBtn = document.getElementById('submitAuthBtn');
    const usernameInput = document.getElementById('usernameInput');
    const usernameWrap = document.getElementById('snUsernameWrap');
    const forgotRow = document.getElementById('snForgotRow');
    const tabLogin = document.getElementById('snTabLogin');
    const tabSignup = document.getElementById('snTabSignup');
    const togText = document.getElementById('toggleText');
    const passInput = document.getElementById('passwordInput');

    if (tabLogin) tabLogin.classList.toggle('active', isLoginMode);
    if (tabSignup) tabSignup.classList.toggle('active', !isLoginMode);

    if (modalTitle && !modalTitle.dataset.customTitle) {
        modalTitle.innerText = isLoginMode ? "Sign In to Supernova Guide" : "Create Free Account";
    }
    if (subBtn) {
        subBtn.innerText = isLoginMode ? "Sign In & Continue" : "Create Account & Continue";
    }
    if (usernameWrap) {
        usernameWrap.style.display = isLoginMode ? 'none' : 'block';
    } else if (usernameInput) {
        usernameInput.style.display = isLoginMode ? 'none' : 'block';
    }
    if (forgotRow) forgotRow.style.display = isLoginMode ? 'flex' : 'none';
    if (passInput) passInput.setAttribute('autocomplete', isLoginMode ? 'current-password' : 'new-password');

    if (togText) {
        togText.innerHTML = isLoginMode
            ? 'New to the platform? <span onclick="toggleMode()">Register</span>'
            : 'Already registered? <span onclick="toggleMode()">Sign In</span>';
    }
}

function wireAuthModalEvents(modal) {
    if (!modal || authModalWired) return;
    authModalWired = true;

    const authForm = document.getElementById('authForm');
    const authError = document.getElementById('authError');
    const authSuccess = document.getElementById('authSuccess');
    const closeBtn = document.getElementById('snAuthCloseBtn');
    const tabLogin = document.getElementById('snTabLogin');
    const tabSignup = document.getElementById('snTabSignup');
    const togglePassBtn = document.getElementById('snTogglePassBtn');
    const resetPassBtn = document.getElementById('snResetPassBtn');

    if (closeBtn) closeBtn.addEventListener('click', () => closeModal());
    modal.addEventListener('click', (e) => {
        if (e.target === modal) closeModal();
    });
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && (modal.classList.contains('open') || modal.style.display === 'flex')) {
            closeModal();
        }
    });

    if (tabLogin) {
        tabLogin.addEventListener('click', () => {
            const modalTitle = document.getElementById('modalTitle');
            if (modalTitle) delete modalTitle.dataset.customTitle;
            setAuthModalMode('login');
        });
    }
    if (tabSignup) {
        tabSignup.addEventListener('click', () => {
            const modalTitle = document.getElementById('modalTitle');
            if (modalTitle) delete modalTitle.dataset.customTitle;
            setAuthModalMode('signup');
        });
    }

    if (togglePassBtn) {
        togglePassBtn.addEventListener('click', () => {
            const passInput = document.getElementById('passwordInput');
            if (!passInput) return;
            const hidden = passInput.type === 'password';
            passInput.type = hidden ? 'text' : 'password';
            togglePassBtn.innerHTML = hidden
                ? '<i class="fa-solid fa-eye-slash"></i>'
                : '<i class="fa-solid fa-eye"></i>';
        });
    }

    if (resetPassBtn) {
        resetPassBtn.addEventListener('click', async () => {
            const email = document.getElementById('emailInput')?.value.trim() || '';
            if (authError) authError.innerText = '';
            if (authSuccess) authSuccess.style.display = 'none';
            if (!email) {
                if (authError) authError.innerText = 'Enter your email address first, then click Reset.';
                return;
            }
            try {
                await sendPasswordResetEmail(auth, email);
                if (authSuccess) {
                    authSuccess.innerText = `Password reset email sent to ${email}.`;
                    authSuccess.style.display = 'block';
                }
            } catch (err) {
                if (authError) authError.innerText = err.message.replace('Firebase: ', '');
            }
        });
    }

    if (authForm) {
        authForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const email = document.getElementById('emailInput')?.value.trim() || '';
            const password = document.getElementById('passwordInput')?.value || '';
            const usernameInput = document.getElementById('usernameInput');
            const username = usernameInput && usernameInput.value.trim()
                ? usernameInput.value.trim()
                : email.split('@')[0];
            const subBtn = document.getElementById('submitAuthBtn');

            if (authError) authError.innerText = '';
            if (authSuccess) authSuccess.style.display = 'none';
            if (subBtn) subBtn.disabled = true;

            try {
                if (isLoginMode) {
                    await signInWithEmailAndPassword(auth, email, password);
                    closeModal();
                    showToast('Signed in! Cloud sync active.');
                } else {
                    const cred = await createUserWithEmailAndPassword(auth, email, password);
                    if (username) {
                        await updateProfile(cred.user, { displayName: username });
                    }
                    currentUser = cred.user;
                    closeModal();
                    syncAuthHeaderAndProfile();
                    showToast('Account created! Cloud sync active.');
                }
                // Current URL (path + search + hash) is preserved automatically by staying in-place.
            } catch (err) {
                if (authError) authError.innerText = err.message.replace('Firebase: ', '');
            } finally {
                if (subBtn) subBtn.disabled = false;
            }
        });
    }
}

export function openAuthModal(options = {}) {
    // Delegate cleanly on landing page
    if (document.getElementById('login-modal') && typeof window.openLoginModal === 'function') {
        window.openLoginModal();
        return;
    }

    const modal = getInjectedOrExistingModal();
    if (!modal) return;

    const modalTitle = document.getElementById('modalTitle');
    const authError = document.getElementById('authError');
    const authSuccess = document.getElementById('authSuccess');
    let reasonEl = document.getElementById('authReasonBanner');

    if (!reasonEl && modal.querySelector('.auth-content')) {
        reasonEl = document.createElement('p');
        reasonEl.id = 'authReasonBanner';
        reasonEl.className = 'sn-auth-reason';
        const titleNode = modal.querySelector('#modalTitle');
        if (titleNode && titleNode.parentNode) {
            titleNode.parentNode.insertBefore(reasonEl, titleNode.nextSibling);
        }
    }

    if (authError) authError.innerText = '';
    if (authSuccess) authSuccess.style.display = 'none';

    const mode = options?.mode === 'signup' ? 'signup' : 'login';
    if (modalTitle) {
        if (options?.title) {
            modalTitle.dataset.customTitle = '1';
            modalTitle.innerText = options.title;
        } else {
            delete modalTitle.dataset.customTitle;
        }
    }
    setAuthModalMode(mode);

    if (reasonEl) {
        if (options?.reason) {
            reasonEl.innerText = options.reason;
            reasonEl.style.display = 'block';
        } else {
            reasonEl.style.display = 'none';
        }
    }

    if (modal.classList.contains('sn-auth-modal')) {
        modal.classList.add('open');
    } else {
        modal.style.display = 'flex';
    }

    setTimeout(() => {
        const focusEl = mode === 'signup'
            ? (document.getElementById('usernameInput') || document.getElementById('emailInput'))
            : document.getElementById('emailInput');
        focusEl?.focus();
    }, 30);
}

export function closeModal() {
    const modal = document.getElementById('authModal');
    const authForm = document.getElementById('authForm');
    if (modal) {
        modal.classList.remove('open');
        if (!modal.classList.contains('sn-auth-modal')) {
            modal.style.display = 'none';
        }
    }
    if (authForm) authForm.reset();
    const authError = document.getElementById('authError');
    const authSuccess = document.getElementById('authSuccess');
    if (authError) authError.innerText = '';
    if (authSuccess) authSuccess.style.display = 'none';
}

// Problem-bank total for guest copy. Read lazily from the unified registry
// (js/data/usaaao_index.js) so auth.js does not eagerly load the problem bank on
// every page; on problem pages the registry is already in the module cache.
let bankTotalCache = null;
function ensureBankTotal(timeoutMs = 400) {
    if (bankTotalCache !== null) return Promise.resolve(bankTotalCache);
    const load = import('./data/usaaao_index.js')
        .then((m) => { bankTotalCache = m.TOTAL_PROBLEMS; return bankTotalCache; })
        .catch(() => null);
    const timeout = new Promise((resolve) => setTimeout(() => resolve(null), timeoutMs));
    return Promise.race([load, timeout]);
}

export function triggerGuestLimitModal(options = {}) {
    ensureBankTotal().then((total) => openGuestLimitModal(options, total));
}

function openGuestLimitModal({ context = 'locked_problem', mode = 'signup' } = {}, bankTotal = null) {
    const count = getGuestSampleCount();
    const limitHit = hasReachedGuestProblemLimit();
    const bankLabel = Number.isFinite(bankTotal) && bankTotal > 0 ? `all ${bankTotal}` : 'all indexed';

    const copyByContext = {
        solution: {
            title: 'Unlock Full LaTeX Solutions',
            reason: limitHit
                ? `You've used all ${GUEST_SAMPLE_LIMIT}/${GUEST_SAMPLE_LIMIT} Guest Preview samples. Sign in or create a free account to unlock full solutions, ${bankLabel} Olympiad problems, and cross-device cloud sync.`
                : `Full worked LaTeX solutions require a free Supernova account. Sign in to unlock solutions and keep browsing right on this page.`
        },
        progress: {
            title: 'Save Progress Across Devices',
            reason: 'Sign in or create a free account to mark problems solved, build your study streak, earn ranks, and sync progress between laptop and phone.'
        },
        notebook: {
            title: 'Unlock Your Mistake Notebook',
            reason: 'Sign in or create a free account to log Mistake Notebook cards, track 1d → 7d → 30d review queues, and sync notes across devices.'
        },
        archive: {
            title: 'Unlock POTD · POTW · POTM Archive',
            reason: 'Past rotation problems, worked solutions, and completion tracking require a free Supernova account. Your current URL will stay open after login.'
        },
        planetarium_drill: {
            title: 'Planetarium Guest Drill Limit Reached',
            reason: 'You have completed your 1 short Planetarium guest drill (unranked, no stats saved). Sign in or create a free account for unlimited Blind-Map Drills, all 88 constellations, 1v1 ELO Arena, and Global Leaderboards.'
        },
        planetarium_arena: {
            title: 'Sign In for 1v1 Arena & ELO',
            reason: 'Free Roam and 1 short guest drill are available without an account. Sign in or create a free account to compete in 1v1 Arena, earn ELO ratings, and save match history.'
        },
        planetarium_records: {
            title: 'Sign In for Global Leaderboards',
            reason: 'Global drill leaderboards, ELO standings, and personal best records require a free Supernova account.'
        },
        locked_problem: {
            title: limitHit ? `Guest Preview Limit Reached (${count}/${GUEST_SAMPLE_LIMIT})` : 'Unlock Full Problem Archive',
            reason: limitHit
                ? `You've explored all ${GUEST_SAMPLE_LIMIT}/${GUEST_SAMPLE_LIMIT} Guest Preview sample problems (Theory, Data/Astro, Observational). Sign in or create a free account to unlock every problem and solution.`
                : `Guest Preview unlocks 3 curated sample problems (${count}/${GUEST_SAMPLE_LIMIT} viewed). Sign in or create a free account to unlock ${bankLabel} problems and solutions.`
        }
    };

    const chosen = copyByContext[context] || copyByContext.locked_problem;
    openAuthModal({
        mode,
        title: chosen.title,
        reason: chosen.reason
    });
}

export function renderGuestPreviewBar(mountContainer, { contextLabel = '' } = {}) {
    ensureSharedAuthAndGuestStyles();
    if (!mountContainer) return null;

    const existing = mountContainer.querySelector('.sn-guest-bar[data-guest-bar="true"]');
    if (isAuthenticated()) {
        if (existing) existing.remove();
        return null;
    }

    const inSubfolder = /\/(practice|handouts)\//i.test(window.location.pathname);
    const prefix = inSubfolder ? '../' : '';
    const currentFile = window.location.pathname.split('/').pop() || '';
    const viewed = getViewedGuestSamples();
    const count = viewed.length;
    const limitReached = count >= GUEST_SAMPLE_LIMIT;

    const bar = existing || document.createElement('div');
    bar.className = `sn-guest-bar${limitReached ? ' limit-reached' : ''}`;
    bar.setAttribute('data-guest-bar', 'true');
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Guest Preview Status');

    const chipsHtml = GUEST_SAMPLE_PROBLEMS.map((sample, idx) => {
        const isViewed = viewed.includes(sample.uniqueId);
        const sampleFile = sample.practiceFile.split('/').pop();
        const isCurrent = inSubfolder && currentFile === sampleFile;
        const href = `${prefix}${sample.practiceFile}`;
        const icon = isViewed ? 'fa-solid fa-circle-check' : 'fa-regular fa-compass';
        return `<a class="sn-guest-sample-chip${isViewed ? ' viewed' : ''}${isCurrent ? ' current' : ''}" href="${href}" title="${sample.source}: ${sample.title}"><i class="${icon}"></i> ${idx + 1}. ${sample.moduleLabel}</a>`;
    }).join('');

    const statusCopy = limitReached
        ? `All ${GUEST_SAMPLE_LIMIT} sample problems explored. <span>Sign in to unlock full solutions, Notebook saving &amp; cloud sync.</span>`
        : `${contextLabel ? `${contextLabel} · ` : ''}<span>3 whitelisted samples unlocked (solutions, Notebook &amp; tracking require login).</span>`;

    bar.innerHTML = `
        <div class="sn-guest-left">
            <span class="sn-guest-counter" id="guest-preview-counter">
                <i class="fa-solid fa-eye"></i> Guest Preview (${count}/${GUEST_SAMPLE_LIMIT})
            </span>
            <div class="sn-guest-copy">${statusCopy}</div>
            <div class="sn-guest-samples">${chipsHtml}</div>
        </div>
        <button type="button" class="sn-guest-cta" data-guest-signin="true">
            <i class="fa-solid fa-right-to-bracket"></i> Sign In / Sign Up
        </button>
    `;

    const ctaBtn = bar.querySelector('[data-guest-signin="true"]');
    if (ctaBtn) {
        ctaBtn.addEventListener('click', () => {
            triggerGuestLimitModal({ context: 'locked_problem', mode: 'signup' });
        });
    }

    if (!existing) {
        mountContainer.prepend(bar);
    }
    return bar;
}

const logoutBtnEl = document.getElementById('logoutBtn');
if (logoutBtnEl) {
    logoutBtnEl.addEventListener('click', () => {
        const inSubfolder = /\/(practice|handouts)\//i.test(window.location.pathname);
        signOut(auth).then(() => window.location.href = inSubfolder ? '../index.html' : 'index.html');
    });
}

// Wire existing #authModal on profile.html at startup
if (document.getElementById('authModal')) {
    wireAuthModalEvents(document.getElementById('authModal'));
}

window.openAuthModal = openAuthModal;
window.closeModal = closeModal;
window.toggleMode = () => {
    const modalTitle = document.getElementById('modalTitle');
    if (modalTitle) delete modalTitle.dataset.customTitle;
    setAuthModalMode(isLoginMode ? 'signup' : 'login');
};

export function triggerConfetti() {
    const colors = ['#35E6FF', '#B39CD0', '#2BE38A'];
    for (let i = 0; i < 45; i++) {
        const d = document.createElement('div');
        d.style.cssText = `width:8px;height:8px;background:${colors[i % 3]};position:fixed;top:50%;left:50%;pointer-events:none;z-index:9999;border-radius:50%;`;
        document.body.appendChild(d);
        const a = Math.random() * Math.PI * 2;
        d.animate([
            { transform: 'translate(0,0)', opacity: 1 },
            { transform: `translate(${Math.cos(a) * 280}px, ${Math.sin(a) * 280}px)`, opacity: 0 }
        ], { duration: 900 }).onfinish = () => d.remove();
    }
}

export function showToast(m) {
    const t = document.createElement('div');
    t.innerText = m;
    t.style.cssText = "position:fixed;bottom:30px;left:50%;transform:translateX(-50%);background:#35E6FF;color:#0A0A0C;padding:10px 22px;border-radius:99px;font-weight:700;font-family:'Space Mono',monospace;font-size:0.82rem;z-index:10000;box-shadow:0 10px 30px rgba(0,0,0,0.6);";
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 3200);
}

// --- GLOBAL USAAAO DIAGRAM PATH RESOLVER (.png -> .jpeg & ../assets/) + SQUARE STYLER ---
(function initGlobalDiagramFixer() {
    const styleEl = document.createElement('style');
    styleEl.textContent = `
        img.user-diagram, .problem-text img, .solution-box img {
            display: block !important;
            width: 340px !important;
            height: 340px !important;
            max-width: 100% !important;
            aspect-ratio: 1 / 1 !important;
            object-fit: contain !important;
            background: #101115 !important;
            border: 1px solid rgba(255, 255, 255, 0.12) !important;
            border-radius: 12px !important;
            padding: 12px !important;
            margin: 18px auto !important;
            cursor: zoom-in;
        }
    `;
    document.head.appendChild(styleEl);

    const inSubfolder = /\/(practice|handouts)\//i.test(window.location.pathname);

    function normalizeDiagramImg(img) {
        if (!img) return;
        const rawSrc = img.getAttribute('src') || '';
        if (!rawSrc || rawSrc.startsWith('http') || rawSrc.startsWith('data:')) return;

        let fixedSrc = rawSrc;
        if (/USAAAO_\d{4}\/Q[\d-]+_USAAAO_\d{4}\.png$/i.test(fixedSrc)) {
            fixedSrc = fixedSrc.replace(/\.png$/i, '.jpeg');
        }
        if (inSubfolder && fixedSrc.startsWith('assets/')) {
            fixedSrc = '../' + fixedSrc;
        }
        if (fixedSrc !== rawSrc) {
            img.setAttribute('src', fixedSrc);
        }
    }

    window.addEventListener('error', (e) => {
        const img = e.target;
        if (!img || img.tagName !== 'IMG') return;
        const src = img.getAttribute('src') || '';
        const step = parseInt(img.dataset.fallbackStep || '0', 10);
        if (step >= 3) return;
        img.dataset.fallbackStep = String(step + 1);

        let nextSrc = src;
        if (inSubfolder && nextSrc.startsWith('assets/')) {
            nextSrc = '../' + nextSrc;
        } else if (/\.png$/i.test(nextSrc)) {
            nextSrc = nextSrc.replace(/\.png$/i, '.jpeg');
        } else if (/\.jpeg$/i.test(nextSrc)) {
            nextSrc = nextSrc.replace(/\.jpeg$/i, '.jpg');
        }
        if (nextSrc !== src) img.src = nextSrc;
    }, true);

    document.addEventListener('DOMContentLoaded', () => {
        document.querySelectorAll('img').forEach(normalizeDiagramImg);
        const obs = new MutationObserver((mutations) => {
            mutations.forEach((m) => {
                m.addedNodes.forEach((node) => {
                    if (node.nodeType === 1) {
                        if (node.tagName === 'IMG') normalizeDiagramImg(node);
                        node.querySelectorAll?.('img').forEach(normalizeDiagramImg);
                    }
                });
            });
        });
        obs.observe(document.body, { childList: true, subtree: true });
    });
})();