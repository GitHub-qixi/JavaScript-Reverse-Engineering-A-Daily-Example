module.exports = async function main(data) {
    "use strict";
    const encoder = new TextEncoder();

    function hexEncode(buffer) {
        return [...new Uint8Array(buffer)].map(byte => byte.toString(16).padStart(2, "0")).join("");
    }

    async function computeHash(text, number, algorithm) {
        if (typeof crypto === "undefined" || !("subtle" in crypto) || !("digest" in crypto.subtle)) {
            throw new Error("Web Crypto is not available. Secure context is required.");
        }
        return hexEncode(await crypto.subtle.digest(algorithm.toUpperCase(), encoder.encode(text + number)));
    }

    async function findMatchingNumber(challenge, salt, algorithm, maxNumber, startNumber = 0) {
        const startTime = Date.now();

        for (let i = startNumber; i <= maxNumber; i++) {
            const hash = await computeHash(salt, i, algorithm);
            if (hash === challenge) {
                return {
                    number: i,
                    took: Date.now() - startTime
                };
            }
        }

        return null;
    }

    // Use the passed-in data as the input
    const input = data;

    try {
        const result = await findMatchingNumber(
            input.challenge,
            input.salt,
            input.algorithm,
            input.maxnumber
        );

        return JSON.stringify({
            algorithm: input.algorithm,
            challenge: input.challenge,
            number: result.number,
            salt: input.salt,
            took: result.took
        });
    } catch (error) {
        console.error("Error:", error.message);
        throw error;
    }
}