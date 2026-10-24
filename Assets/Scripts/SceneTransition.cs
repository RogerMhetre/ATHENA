
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;
using System.Collections;

public class SceneTransition : MonoBehaviour
{
    [Header("Fade Settings")]
    public Image fadeImage;
    public float fadeDuration = 1f;

    private bool isTransitioning = false;

    public void LoadNextScene(string sceneName)
    {
        if (isTransitioning)
            return;

        if (string.IsNullOrEmpty(sceneName))
        {
            Debug.LogError("SceneTransition: Scene name is empty!");
            return;
        }

        if (!Application.CanStreamedLevelBeLoaded(sceneName))
        {
            Debug.LogError(
                "SceneTransition: Cannot load '" + sceneName +
                "'. Check the exact scene name and Build Profiles Scene List."
            );
            return;
        }

        isTransitioning = true;
        StartCoroutine(FadeAndLoad(sceneName));
    }

    private IEnumerator FadeAndLoad(string sceneName)
    {
        // If no fade image is assigned, load the scene directly.
        if (fadeImage == null)
        {
            Debug.LogWarning(
                "SceneTransition: Fade Image is not assigned. " +
                "Loading scene without a fade."
            );

            SceneManager.LoadScene(sceneName);
            yield break;
        }

        // Keep the fade image visible above the other UI.
        fadeImage.gameObject.SetActive(true);
        fadeImage.transform.SetAsLastSibling();

        Color color = fadeImage.color;
        float startAlpha = color.a;
        float elapsed = 0f;

        while (elapsed < fadeDuration)
        {
            elapsed += Time.unscaledDeltaTime;

            color.a = Mathf.Lerp(
                startAlpha,
                1f,
                Mathf.Clamp01(elapsed / fadeDuration)
            );

            fadeImage.color = color;
            yield return null;
        }

        color.a = 1f;
        fadeImage.color = color;

        // Load the requested scene after the fade.
        SceneManager.LoadScene(sceneName);
    }
}
