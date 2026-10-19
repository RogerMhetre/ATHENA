using System.Collections;
using TMPro;
using UnityEngine;

public class Chapter2Scene1Manager : MonoBehaviour
{
    public GameObject stretching;
    public GameObject normal;
    public GameObject packing;

    public GameObject dialogueBox;
    public TextMeshProUGUI dialogueText;

    public GameObject fadePanel;

    private int sceneStep = 0;
    private bool isTransitioning = false;

    void Start()
    {
        // Starting state
        stretching.SetActive(true);
        normal.SetActive(false);
        packing.SetActive(false);

        dialogueBox.SetActive(false);

        // Fade panel starts invisible
        fadePanel.SetActive(true);

        CanvasGroup fade = fadePanel.GetComponent<CanvasGroup>();

        if (fade != null)
            fade.alpha = 0f;
    }

    void Update()
    {
        // Prevent navigation during fade animation
        if (isTransitioning)
            return;

        // E KEY - FORWARD
        if (Input.GetKeyDown(KeyCode.E))
        {
            NextStep();
        }

        // Q KEY - BACKWARD
        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousStep();
        }
    }

    void NextStep()
    {
        if (sceneStep == 0)
        {
            // Stretching → Normal
            stretching.SetActive(false);
            normal.SetActive(true);
            packing.SetActive(false);

            dialogueBox.SetActive(true);

            dialogueText.text =
                "What a wonderful night! Yesterday I learnt about the CIA Triad. " +
                "That mysterious figure ATHENA was really interesting. " +
                "I wish to see her again and learn new things.";

            sceneStep = 1;
        }
        else if (sceneStep == 1)
        {
            sceneStep = 2;
            StartCoroutine(ChangeToPacking());
        }
    }

    void PreviousStep()
    {
        if (sceneStep == 2)
        {
            // Return to Normal character
            StopAllCoroutines();
            isTransitioning = false;

            CanvasGroup fade = fadePanel.GetComponent<CanvasGroup>();

            if (fade != null)
                fade.alpha = 0f;

            fadePanel.SetActive(true);

            packing.SetActive(false);
            stretching.SetActive(false);
            normal.SetActive(true);

            dialogueBox.SetActive(true);

            dialogueText.text =
                "What a wonderful night! Yesterday I learnt about the CIA Triad. " +
                "That mysterious figure ATHENA was really interesting. " +
                "I wish to see her again and learn new things.";

            sceneStep = 1;
        }
        else if (sceneStep == 1)
        {
            // Return to starting state
            normal.SetActive(false);
            packing.SetActive(false);
            stretching.SetActive(true);

            dialogueBox.SetActive(false);

            sceneStep = 0;
        }
    }

    IEnumerator ChangeToPacking()
    {
        isTransitioning = true;

        CanvasGroup fade = fadePanel.GetComponent<CanvasGroup>();

        if (fade == null)
        {
            Debug.LogError("CanvasGroup is missing from Fade Panel!");
            isTransitioning = false;
            yield break;
        }

        fadePanel.SetActive(true);

        // Start transparent
        fade.alpha = 0f;

        // Fade to black
        while (fade.alpha < 1f)
        {
            fade.alpha += Time.deltaTime * 2f;
            fade.alpha = Mathf.Clamp01(fade.alpha);
            yield return null;
        }

        // Change character while screen is black
        normal.SetActive(false);
        stretching.SetActive(false);
        packing.SetActive(true);

        dialogueText.text =
            "Now I should leave for college. I'm getting late.";

        dialogueBox.SetActive(true);

        // Fade back in
        while (fade.alpha > 0f)
        {
            fade.alpha -= Time.deltaTime * 2f;
            fade.alpha = Mathf.Clamp01(fade.alpha);
            yield return null;
        }

        fade.alpha = 0f;

        isTransitioning = false;
    }
}