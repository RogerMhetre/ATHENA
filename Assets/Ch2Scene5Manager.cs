using System.Collections;
using TMPro;
using UnityEngine;

public class Ch2Scene5Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TMP_Text dialogueText;
    public GameObject fadePanel;

    [Header("Backgrounds")]
    public GameObject scene5BG;
    public GameObject onePCDisconnected;
    public GameObject allPCDisconnected;

    [Header("Rohan Sprites")]
    public GameObject rohanNormal;
    public GameObject rohanTalking;
    public GameObject rohanSurprised;

    [Header("Raj Sprites")]
    public GameObject rajNormal;
    public GameObject rajTalking;
    public GameObject rajSurprised;

    [Header("Simran Sprites")]
    public GameObject simranNormal;
    public GameObject simranTalking;
    public GameObject simranSurprised;

    private int dialogueIndex = 0;
    private CanvasGroup fadeCanvasGroup;
    private bool isFading = false;

    // =========================
    // NAVIGATION HISTORY
    // =========================

    private class SceneSnapshot
    {
        public int dialogueIndex;
        public string dialogueText;
        public bool[] activeStates;
        public float fadeAlpha;
    }

    private System.Collections.Generic.Stack<SceneSnapshot> history =
        new System.Collections.Generic.Stack<SceneSnapshot>();

    private GameObject[] sceneObjects;

    void Start()
    {
        // ==========================================
        // FADE PANEL
        // ==========================================

        fadeCanvasGroup = fadePanel.GetComponent<CanvasGroup>();

        if (fadeCanvasGroup == null)
        {
            fadeCanvasGroup = fadePanel.AddComponent<CanvasGroup>();
        }

        fadeCanvasGroup.alpha = 0f;
        fadePanel.SetActive(true);

        // ==========================================
        // BACKGROUNDS
        // ==========================================

        scene5BG.SetActive(true);
        onePCDisconnected.SetActive(false);
        allPCDisconnected.SetActive(false);

        // ==========================================
        // CHARACTER SPRITES
        // ==========================================

        // Rohan
        rohanNormal.SetActive(true);
        rohanTalking.SetActive(false);
        rohanSurprised.SetActive(false);

        // Raj
        rajNormal.SetActive(true);
        rajTalking.SetActive(false);
        rajSurprised.SetActive(false);

        // Simran
        simranNormal.SetActive(false);
        simranTalking.SetActive(true);
        simranSurprised.SetActive(false);

        // ==========================================
        // FIRST DIALOGUE
        // ==========================================

        dialogueText.text =
            "Ahhh!!! This Java Practical is so boring";

        // ==========================================
        // REGISTER OBJECTS FOR NAVIGATION HISTORY
        // ==========================================

        sceneObjects = new GameObject[]
        {
            scene5BG,
            onePCDisconnected,
            allPCDisconnected,

            rohanNormal,
            rohanTalking,
            rohanSurprised,

            rajNormal,
            rajTalking,
            rajSurprised,

            simranNormal,
            simranTalking,
            simranSurprised
        };
    }

    void Update()
    {
        // Prevent navigation while the fade animation is running
        if (isFading)
            return;

        // E KEY - FORWARD
        if (Input.GetKeyDown(KeyCode.E))
        {
            SaveSnapshot();
            NextDialogue();
        }

        // Q KEY - BACKWARD
        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousDialogue();
        }
    }

    // ==========================================
    // SAVE CURRENT SCENE STATE
    // ==========================================

    void SaveSnapshot()
    {
        SceneSnapshot snapshot = new SceneSnapshot();

        snapshot.dialogueIndex = dialogueIndex;
        snapshot.dialogueText = dialogueText.text;

        snapshot.activeStates = new bool[sceneObjects.Length];

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            snapshot.activeStates[i] = sceneObjects[i].activeSelf;
        }

        snapshot.fadeAlpha = fadeCanvasGroup.alpha;

        history.Push(snapshot);
    }

    // ==========================================
    // BACKWARD NAVIGATION
    // ==========================================

    void PreviousDialogue()
    {
        if (history.Count == 0)
            return;

        // Stop any running animation
        StopAllCoroutines();

        isFading = false;

        // Restore the previous scene state
        SceneSnapshot snapshot = history.Pop();

        dialogueIndex = snapshot.dialogueIndex;
        dialogueText.text = snapshot.dialogueText;

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            sceneObjects[i].SetActive(snapshot.activeStates[i]);
        }

        // Restore fade transparency
        fadeCanvasGroup.alpha = snapshot.fadeAlpha;
    }

    // ==========================================
    // NEXT DIALOGUE
    // ==========================================

    void NextDialogue()
    {
        dialogueIndex++;

        switch (dialogueIndex)
        {
            // ==========================================
            // RAJ
            // ==========================================

            case 1:

                simranTalking.SetActive(false);
                simranNormal.SetActive(true);

                rajNormal.SetActive(false);
                rajTalking.SetActive(true);

                rohanNormal.SetActive(true);
                rohanTalking.SetActive(false);

                dialogueText.text =
                    "Nahhh It aint....Do the practicals honestly and see its very much interesting";

                break;

            // ==========================================
            // ROHAN
            // ==========================================

            case 2:

                rajTalking.SetActive(false);
                rajNormal.SetActive(true);

                rohanNormal.SetActive(false);
                rohanTalking.SetActive(true);

                simranNormal.SetActive(true);
                simranTalking.SetActive(false);

                dialogueText.text =
                    "Ahhh yesss I totally agree with it";

                break;

            // ==========================================
            // RAJ
            // ==========================================

            case 3:

                rohanTalking.SetActive(false);
                rohanNormal.SetActive(true);

                rajNormal.SetActive(false);
                rajTalking.SetActive(true);

                dialogueText.text =
                    "Yep Broo";

                break;

            // ==========================================
            // SIMRAN
            // ==========================================

            case 4:

                rajTalking.SetActive(false);
                rajNormal.SetActive(true);

                simranNormal.SetActive(false);
                simranTalking.SetActive(true);

                dialogueText.text =
                    "I only like the GUI practical.. Its kinda interesting";

                break;

            // ==========================================
            // ROHAN
            // ==========================================

            case 5:

                simranTalking.SetActive(false);
                simranNormal.SetActive(true);

                rohanNormal.SetActive(false);
                rohanTalking.SetActive(true);

                dialogueText.text =
                    "Ahh but today the computers are pretty slow arent they?";

                break;

            // ==========================================
            // SIMRAN
            // ==========================================

            case 6:

                rohanTalking.SetActive(false);
                rohanNormal.SetActive(true);

                simranNormal.SetActive(false);
                simranTalking.SetActive(true);

                dialogueText.text =
                    "Yess indeed they are slow and mine computer sends weird requests....I didnt open anything tho";

                break;

            // ==========================================
            // ONE PC DISCONNECTED
            // BACKGROUND ONLY
            // ==========================================

            case 7:

                HideAllCharacters();

                scene5BG.SetActive(false);
                onePCDisconnected.SetActive(true);
                allPCDisconnected.SetActive(false);

                dialogueText.text =
                    "<i>(One PC got disconnected)</i>";

                break;

            // ==========================================
            // ROHAN APPEARS
            // ==========================================

            case 8:

                onePCDisconnected.SetActive(true);

                // Rohan - Surprised
                rohanNormal.SetActive(false);
                rohanTalking.SetActive(false);
                rohanSurprised.SetActive(true);

                // Raj - Normal
                rajNormal.SetActive(true);
                rajTalking.SetActive(false);
                rajSurprised.SetActive(false);

                // Simran - Normal
                simranNormal.SetActive(true);
                simranTalking.SetActive(false);
                simranSurprised.SetActive(false);

                dialogueText.text =
                    "Ahh you see this mine Pc just disconnected ahh!!";

                break;

            // ==========================================
            // ALL PCs DISCONNECTED
            // BACKGROUND ONLY
            // ==========================================

            case 9:

                HideAllCharacters();

                onePCDisconnected.SetActive(false);
                allPCDisconnected.SetActive(true);
                scene5BG.SetActive(false);

                dialogueText.text =
                    "<i>(All the PCs got disconnected)</i>";

                break;

            // ==========================================
            // SIMRAN APPEARS
            // ==========================================

            case 10:

                allPCDisconnected.SetActive(true);

                // Rohan - Normal
                rohanSurprised.SetActive(false);
                rohanNormal.SetActive(true);
                rohanTalking.SetActive(false);

                // Raj - Normal
                rajNormal.SetActive(true);
                rajTalking.SetActive(false);
                rajSurprised.SetActive(false);

                // Simran - Surprised
                simranNormal.SetActive(false);
                simranTalking.SetActive(false);
                simranSurprised.SetActive(true);

                dialogueText.text =
                    "Whaatttt mine to PC disconnected!!";

                break;

            // ==========================================
            // RAJ REACTS
            // ==========================================

            case 11:

                // Simran - Surprised
                simranSurprised.SetActive(true);
                simranNormal.SetActive(false);
                simranTalking.SetActive(false);

                // Raj - Surprised
                rajNormal.SetActive(false);
                rajTalking.SetActive(false);
                rajSurprised.SetActive(true);

                // Rohan - Normal
                rohanNormal.SetActive(true);
                rohanTalking.SetActive(false);
                rohanSurprised.SetActive(false);

                dialogueText.text =
                    "Heinnnn???? This is very unusual ahh!!! What the hell is happening";

                break;

            // ==========================================
            // FINAL REALIZATION
            // ==========================================

            case 12:

                dialogueText.text =
                    "Something is spreading through the college network...";

                break;

            // ==========================================
            // FINAL REALIZATION 2
            // ==========================================

            case 13:

                dialogueText.text =
                    "One by one, all the computers in the lab are shutting down...";

                break;

            // ==========================================
            // FINAL FADE
            // ==========================================

            case 14:

                StartCoroutine(FadeOutAtEnd());

                break;
        }
    }

    // ==========================================
    // HIDE ALL CHARACTERS
    // ==========================================

    void HideAllCharacters()
    {
        // Rohan
        rohanNormal.SetActive(false);
        rohanTalking.SetActive(false);
        rohanSurprised.SetActive(false);

        // Raj
        rajNormal.SetActive(false);
        rajTalking.SetActive(false);
        rajSurprised.SetActive(false);

        // Simran
        simranNormal.SetActive(false);
        simranTalking.SetActive(false);
        simranSurprised.SetActive(false);
    }

    // ==========================================
    // FINAL FADE OUT
    // ==========================================

    IEnumerator FadeOutAtEnd()
    {
        isFading = true;

        // Remove dialogue
        dialogueText.text = "";

        // Fade to black
        yield return StartCoroutine(Fade(0f, 1f, 1.5f));

        // Keep screen black
        fadeCanvasGroup.alpha = 1f;

        isFading = false;
    }

    // ==========================================
    // FADE FUNCTION
    // ==========================================

    IEnumerator Fade(float startAlpha, float endAlpha, float duration)
    {
        float elapsed = 0f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;

            float alpha = Mathf.Lerp(
                startAlpha,
                endAlpha,
                elapsed / duration
            );

            fadeCanvasGroup.alpha = alpha;

            yield return null;
        }

        fadeCanvasGroup.alpha = endAlpha;
    }
}